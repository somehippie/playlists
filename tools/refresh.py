#!/usr/bin/env python3
# Copyright 2026 Paolo Bonaccorsi (somehippie), https://github.com/somehippie/playlists
# SPDX-License-Identifier: Apache-2.0
"""Refresh data/playlists.json from the public Spotify pages.

Run from the repo root:

    python tools/refresh.py

For every month in data/playlists.json it re-reads the Spotify playlist (name, songs, cover,
cover colour) and recomputes the 8x8 mosaic colours when the cover changed (that part needs
Pillow: pip install pillow). A playlist that can't be fetched keeps its old data. Nothing is
ever deleted.

Adding a month: append an entry to "months" with just a key and links, for example
    {"key": "2026-12", "spotify": "https://open.spotify.com/playlist/...", "youtube": "https://www.youtube.com/playlist?list=..."}
Adding a year-end compilation: append to "compilations"
    {"key": "midyears-26-27", "from": "2026-06", "to": "2027-05", "spotify": "...", "youtube": "..."}
and, once it has a cover photo, put the photo in covers/ and add
    "cover": "covers/midyears-26-27.webp", "coverAlt": "what the photo shows"
(the script works out the photo's colours).
The GitHub Action in .github/workflows runs this script on every change to data/playlists.json
and every Monday.

It also reads each month's YouTube playlist and notes which video is which song: a song's fifth
value is its video there, so the song's YouTube link opens it inside the playlist. A song that isn't
in the YouTube playlist has no fifth value, and its link searches YouTube instead. If YouTube can't be
read, the videos already in the file stay.

Limit: Spotify's embed page lists only the first 100 songs of a playlist. Monthly playlists are
well under that. A compilation's list is only replaced when Spotify returns all of it (fewer than
100 songs); a longer one keeps the list already in the file.
"""
import datetime
import difflib
import io
import json
import os
import pathlib
import re
import sys
import time
import unicodedata
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "playlists.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
NBSP = " "
EMBED_CAP = 100


def get(url, tries=3, data=None):
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={
                "User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", **({"Content-Type": "application/json"} if data else {})})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def spotify_id(value):
    value = (value or "").strip()
    m = re.search(r"playlist[/:]([A-Za-z0-9]{22})", value) or re.fullmatch(r"([A-Za-z0-9]{22})", value)
    return m.group(1) if m else None


def youtube_id(value):
    value = (value or "").strip()
    m = (re.search(r"[?&]list=([A-Za-z0-9_-]+)", value)
         or re.search(r"/browse/VL([A-Za-z0-9_-]+)", value)
         or re.fullmatch(r"(?:VL)?((?:PL|OL|UU|FL|RD)[A-Za-z0-9_-]+)", value))
    return m.group(1) if m else None


def parse_embed(html):
    """Pull the playlist out of Spotify's embed page (the JSON in its __NEXT_DATA__ script)."""
    m = re.search(rb'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S)
    if not m:
        raise ValueError("Spotify's embed page had no playlist data")
    entity = json.loads(m.group(1))["props"]["pageProps"]["state"]["data"]["entity"]
    tracks = []
    for t in entity.get("trackList") or []:
        tid = (t.get("uri") or "").split(":")[-1]
        if not tid:
            continue
        # Spotify separates artists with "," + no-break space; a plain ", " belongs to a name.
        artists = [a.strip() for a in (t.get("subtitle") or "").split("," + NBSP) if a.strip()]
        seconds = (int(t.get("duration") or 0) + 500) // 1000  # round half up, like the browser
        tracks.append([tid, t.get("title") or "", artists, seconds])
    sources = sorted((entity.get("coverArt") or {}).get("sources") or [], key=lambda s: s.get("width") or 0)
    big = sources[-1]["url"] if sources else ""
    small = next((s["url"] for s in sources if (s.get("width") or 0) >= 64), big)
    bg = (entity.get("visualIdentity") or {}).get("backgroundBase") or {}
    rgb = [bg.get("red", 83), bg.get("green", 83), bg.get("blue", 83)]
    return {"name": entity.get("name") or entity.get("title") or "", "tracks": tracks,
            "cover": big, "cover_small": small, "rgb": rgb}


def walk(node):
    """Every dict inside a piece of JSON, in order."""
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def seconds(text):
    m = re.fullmatch(r"(?:(\d+):)?(\d{1,2}):(\d{2})", (text or "").strip())
    return int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) if m else 0


def parse_videos(page, yid):
    """The playlist's own videos as [id, title, channel, seconds]; YouTube has two layouts for them."""
    def text(o):
        return (o or {}).get("simpleText") or "".join(r.get("text", "") for r in (o or {}).get("runs", []))

    out = []
    for d in walk(page):
        v = d.get("playlistVideoRenderer")
        if v and v.get("videoId"):
            out.append([v["videoId"], text(v.get("title")), text(v.get("shortBylineText")), int(v.get("lengthSeconds") or 0)])
        v = d.get("lockupViewModel")
        if v and any(w.get("playlistId") == yid and w.get("videoId") == v.get("contentId") for w in walk(v)):
            meta = (v.get("metadata") or {}).get("lockupMetadataViewModel") or {}
            by = next((t["content"] for t in walk(meta.get("metadata")) if isinstance(t.get("content"), str)), "")
            length = next((n for n in (seconds(t.get("text")) for t in walk(v.get("contentImage")) if isinstance(t.get("text"), str)) if n), 0)
            out.append([v["contentId"], (meta.get("title") or {}).get("content", ""), by, length])
    return out


def youtube_videos(yid):
    """Every video in a public YouTube playlist, in order, 100 at a time."""
    html = get(f"https://www.youtube.com/playlist?list={yid}&hl=en&gl=US").decode("utf-8", "replace")
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\});\s*</script>", html, re.S)
    if not m:
        raise ValueError("no playlist data in the page")
    page = json.loads(m.group(1))
    version = re.search(r'"(?:INNERTUBE_CLIENT_VERSION|INNERTUBE_CONTEXT_CLIENT_VERSION|clientVersion)":"([^"]+)"', html)
    client = {"clientName": "WEB", "clientVersion": version.group(1) if version else "2.20261201.00.00", "hl": "en", "gl": "US"}
    out, seen, tried, waiting = [], set(), set(), []
    for _ in range(30):
        new = [v for v in parse_videos(page, yid) if v[0] not in seen]
        for v in new:
            if v[0] not in seen:
                seen.add(v[0])
                out.append(v)
        # a page can offer several "more" tokens (songs, suggestions); follow each once, the newest page's first
        more = [t for t in ((d.get("continuationCommand") or {}).get("token") for d in walk(page) if isinstance(d.get("continuationCommand"), dict))
                if t and t not in tried and t not in waiting]
        waiting = more + waiting
        if not waiting:
            break
        token = waiting.pop(0)
        tried.add(token)
        try:
            page = json.loads(get("https://www.youtube.com/youtubei/v1/browse?prettyPrint=false", tries=2,
                                  data=json.dumps({"context": {"client": client}, "continuation": token}).encode()))
        except Exception:
            page = {}  # that token led nowhere; the videos read so far still count
    return out


def plain(text):
    text = unicodedata.normalize("NFKD", text or "").casefold().replace("&", " and ")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", text.replace("'", "").replace("\u2019", "").replace("$", "s")))


def bare(title):
    """A song title without (feat. ...), [Official Video], - Single Version and the like."""
    return plain(re.sub(r"[(\[](?:feat|ft|with|prod|official|lyric|audio|visuali)[^)\]]*[)\]]|\s-\s.*$", " ", title, flags=re.I)) or plain(title)


def match_videos(tracks, videos):
    """{Spotify song id: YouTube video id}, for songs that are clearly in the playlist. Each video is used once."""
    pairs = []
    for i, t in enumerate(tracks):
        want, names = bare(t[1]), [plain(a) for a in t[2]]
        for j, (vid, title, by, length) in enumerate(videos):
            whole, off = plain(title), abs(length - t[3]) if length else None
            alike = 1.0 if f" {want} " in f" {whole} " else difflib.SequenceMatcher(None, want, bare(title)).ratio()
            who = any(n and f" {n} " in f" {whole} {plain(by)} " for n in names)
            if alike < .72 or not (who or (off is not None and off <= 3)):
                continue
            near = 1 - min(1, off / 30) if off is not None else 0
            pairs.append((alike + .5 * who + .4 * near - .001 * abs(i - j), i, j))
    found, used = {}, set()
    for _, i, j in sorted(pairs, reverse=True):
        if i not in found and j not in used:
            found[i] = j
            used.add(j)
    return {tracks[i][0]: videos[j][0] for i, j in found.items()}


def pixels(image_bytes):
    """Average a cover down to 8x8 colours, returned as 64 hex triples in one string."""
    from PIL import Image  # optional dependency
    im = Image.open(io.BytesIO(image_bytes)).convert("RGB").resize((64, 64), Image.LANCZOS)
    px, out = im.load(), []
    for gy in range(8):
        for gx in range(8):
            r = g = b = 0
            for y in range(gy * 8, gy * 8 + 8):
                for x in range(gx * 8, gx * 8 + 8):
                    pr, pg, pb = px[x, y]
                    r, g, b = r + pr, g + pg, b + pb
            out.append("%02x%02x%02x" % ((r + 32) // 64, (g + 32) // 64, (b + 32) // 64))
    return "".join(out)


def dump(data):
    """Readable, diff-friendly JSON: one song per line."""
    lists = ("compilations", "months")
    out = ["{"]
    for k in [k for k in data if k not in lists]:
        out.append(f"  {json.dumps(k)}: {json.dumps(data[k], ensure_ascii=False)},")
    present = [k for k in lists if k in data]
    for n, name in enumerate(present):
        items = data[name]
        if name == "months":
            items = sorted(items, key=lambda m: m.get("key", ""))
        out.append(f"  {json.dumps(name)}: [")
        for i, m in enumerate(items):
            out.append("    {")
            for k in [k for k in m if k != "tracks"]:
                out.append(f"      {json.dumps(k)}: {json.dumps(m[k], ensure_ascii=False)},")
            tracks = m.get("tracks") or []
            out.append('      "tracks": [')
            for j, t in enumerate(tracks):
                out.append("        " + json.dumps(t, ensure_ascii=False) + ("," if j < len(tracks) - 1 else ""))
            out.append("      ]")
            out.append("    }" + ("," if i < len(items) - 1 else ""))
        out.append("  ]" + ("," if n < len(present) - 1 else ""))
    out.append("}")
    return "\n".join(out) + "\n"


def refresh(data, log):
    changed = False

    def setv(obj, key, value):
        nonlocal changed
        if obj.get(key) != value:
            obj[key] = value
            changed = True

    def links(item, label):
        sid = spotify_id(item.get("spotify"))
        if not sid:
            log(f"{label}: no Spotify playlist link")
            return None
        setv(item, "spotify", sid)
        if item.get("youtube"):
            yid = youtube_id(item["youtube"])
            if yid:
                setv(item, "youtube", yid)
            else:
                log(f"{label}: couldn't read the YouTube link, left it as is")
        try:
            return parse_embed(get(f"https://open.spotify.com/embed/playlist/{sid}"))
        except Exception as e:  # keep old data
            log(f"{label}: Spotify didn't answer ({e}); kept the old data")
            return None

    def videos(item, label, tracks):
        """The songs, each with its video in the item's YouTube playlist when it's there."""
        known = {t[0]: t[4] for t in item.get("tracks") or [] if len(t) > 4}
        yid = youtube_id(item.get("youtube"))
        if yid:
            try:
                seen = youtube_videos(yid)
                if not seen:
                    raise ValueError("it returned no videos")
                known = match_videos(tracks, seen)
                if len(known) < len(tracks):
                    log(f"{label}: {len(known)} of {len(tracks)} songs found in the YouTube playlist ({len(seen)} videos); not there: "
                        + ", ".join(t[1] for t in tracks if t[0] not in known)[:400])
            except Exception as e:
                log(f"{label}: couldn't read the YouTube playlist ({e}); kept the videos already known")
        return [t[:4] + ([known[t[0]]] if t[0] in known else []) for t in tracks]

    for m in data.get("months", []):
        key = m.get("key", "")
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", key):
            log(f"Skipped a month without a YYYY-MM key: {json.dumps(m)[:80]}")
            continue
        info = links(m, key)
        if not info:
            continue
        if not info["tracks"] and m.get("tracks"):
            log(f"{key}: Spotify returned no songs; kept the old list")
        else:
            setv(m, "tracks", videos(m, key, info["tracks"]))
        if info["name"]:
            setv(m, "name", info["name"])
        setv(m, "rgb", info["rgb"])
        has_pixels = bool(re.fullmatch(r"[0-9a-f]{384}", m.get("pixels") or ""))
        if info["cover"] and (m.get("cover") != info["cover"] or not has_pixels):
            try:
                setv(m, "pixels", pixels(get(info["cover_small"])))
                setv(m, "cover", info["cover"])
            except ImportError:
                log("Pillow isn't installed (pip install pillow), so cover colours weren't refreshed")
                setv(m, "cover", info["cover"])
            except Exception as e:
                log(f"{key}: couldn't read the cover image ({e})")

    for c in data.get("compilations", []):
        label = c.get("name") or c.get("key") or "compilation"
        cover_colours(c, label, setv, log)
        info = links(c, label)
        if not info:
            continue
        if info["name"]:
            setv(c, "name", info["name"])
        if 0 < len(info["tracks"]) < EMBED_CAP:
            setv(c, "tracks", videos(c, label, info["tracks"]))
            setv(c, "songs", len(info["tracks"]))
        elif c.get("tracks"):  # over 100 songs: the list in the file stays, its videos are kept up to date
            setv(c, "tracks", videos(c, label, c["tracks"]))
        elif info["tracks"]:
            setv(c, "tracks", videos(c, label, info["tracks"]))
            log(f"{label}: Spotify only shows the first {EMBED_CAP} songs here; the rest of the list needs a one-time manual update")
    return changed


def cover_colours(c, label, setv, log):
    """A compilation can have its own cover photo in the repo ("cover": "covers/....webp").
    Keep its 8x8 colours (they tint its page) in step with that file. Tiny differences between
    Pillow versions are ignored, so the file only changes when the photo does."""
    cover = c.get("cover") or ""
    if not cover or re.match(r"[a-z]+:", cover):
        return
    path = (ROOT / cover).resolve()
    if ROOT not in path.parents or not path.is_file():
        log(f"{label}: the cover file {cover} isn't in the repo")
        return
    try:
        new = pixels(path.read_bytes())
    except ImportError:
        log("Pillow isn't installed (pip install pillow), so cover colours weren't refreshed")
        return
    except Exception as e:
        log(f"{label}: couldn't read {cover} ({e})")
        return
    old = c.get("pixels") or ""
    if not re.fullmatch(r"[0-9a-f]{384}", old) or max(abs(int(new[i:i + 2], 16) - int(old[i:i + 2], 16)) for i in range(0, 384, 2)) > 3:
        setv(c, "pixels", new)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    notes = []
    changed = refresh(data, notes.append)
    if changed:
        data["updated"] = datetime.date.today().isoformat()
        DATA.write_text(dump(data), encoding="utf-8")
    prefix = "::warning::" if "GITHUB_ACTIONS" in os.environ else "warning: "
    for n in notes:
        print(prefix + n)
    print("Updated data/playlists.json" if changed else "Already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
