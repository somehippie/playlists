# Monthly Rotation - Music Calendar

A calendar of my monthly playlists, June 2025 onward, on Spotify and YouTube.

**Live:** https://somehippie.github.io/playlists/

Each year is pressed as one record at the top of the page: twelve grooves, one per month, from June at the edge to May by the label, each groove coloured from that month's Spotify cover, with the year-end compilation as the label. Tap a groove to play that month, drag the arm to it, or slide a finger across the record while its label flips through each month's cover; Surprise me spins the record and drops the needle on a random month. The line above the month's name says what's on the record. [DESIGN.md](DESIGN.md) explains the design and the research behind it.

Years run June to May. Below the record, every month stands in a crate, newest at the front, the way records stand in a shop's bin. It starts at the back on the oldest, Midyears 25'26, and as you scroll down the page, on a phone or a laptop, each month stands up in front of the last until the newest is at the front, with divider tabs for each season and year and each year's compilation at the back of that year. A flick down the page lands on the crate's first record and the crate stops you again on its last, so it can't be scrolled past by accident. Tap a record further back to pull it forward, tap the front one for its songs, or hit Put it on and it slides out of its sleeve and flies up onto the turntable, which plays it. Skip the crate takes you straight past it. "See them all" swaps the crate for the full calendar: each year opens with its year-end compilation on its own cover photo (Midyears 25'26 for June 2025 to May 2026), then its seasons and months, latest at the top. A small label next to the newest year, and a price sticker on the crate, say what's coming up next and how many days away it is. Each month is a sleeve made from its Spotify cover, averaged down to 8×8 colours, with its record inside: point at one and the record slides out, and the record of whatever's playing stays out, turning. Tap one for the songs, each linked to Spotify, YouTube and, through song.link, the other apps it's on, which songs made the year-end cut, and the same month a year earlier. Play a whole month or any single song in the player bar at the bottom, which keeps going while you browse. On phones and tablets, where Spotify's player only plays 30-second previews, each month leads with Open in Spotify and Open in YouTube, and the player bar is there for previews. On a phone, swipe sideways on a month to flip to the next one. Next to the profile links, a sun, a sunset and a moon pick the colours: Light (white), Dusk (the purple, which everyone starts on) or Dark (near black). The pick is remembered on that device. Under the crate, Liner notes folds away search across every song, songs per month, and the artists who keep coming back; tap it to open them, or press / to jump straight into search.

It's also an app. On a phone, people who keep coming back (a third day of visiting, or a second day after playing something) see a small note under the profile links: on Android it installs in one tap, on iPhone it's added from the Share menu. Dismissed once, it stays gone. Add `?app-note` to the address to see it any time.

## What's in the repo

| File | What it does |
| --- | --- |
| `index.html` | The whole site: calendar, month pages, players, search, stats |
| `data/playlists.json` | Every month's and every year-end compilation's links, songs and cover colours. The only file you edit |
| `covers/` | Cover photos for the year-end compilations |
| `tools/refresh.py` | Re-reads the playlists from Spotify and updates the data file |
| `.github/workflows/refresh.yml` | Runs the refresh every Monday and whenever the data file changes |
| `fonts/` | Archivo, the site's typeface, self-hosted under the SIL Open Font License |
| `icons/`, `manifest.webmanifest` | The favicon and app icons, so the site can be added to a phone's home screen |
| `og.jpg` | The picture shown when the link is shared |
| `DESIGN.md` | How the site looks and why |

## Add a new month

Add one entry to `"months"` in `data/playlists.json` (GitHub's web editor is fine) and commit:

```json
{"key": "2026-12", "spotify": "https://open.spotify.com/playlist/…", "youtube": "https://www.youtube.com/playlist?list=…"},
```

Leave out `"youtube"` if that month isn't on YouTube yet. The site shows months as Jun'26, Sep'26 and so on, whatever the playlist itself is called. Within a few minutes the Action fills in the name, songs and cover colours, commits them, and GitHub Pages republishes. Songs you add to a playlist later show up after the Monday refresh, or right away if you run the workflow by hand (Actions tab → Refresh playlist data → Run workflow).

## Add the year-end compilation

When the year's compilation is ready, add it to `"compilations"`:

```json
{"key": "midyears-26-27", "from": "2026-06", "to": "2027-05", "spotify": "https://open.spotify.com/playlist/…", "youtube": "https://www.youtube.com/playlist?list=…"}
```

It appears at the end of its year. To give it a cover, put a square photo in `covers/` (about 900 pixels wide is plenty) and add these two fields to its entry:

```json
"cover": "covers/midyears-26-27.webp", "coverAlt": "What the photo shows, for screen readers"
```

The Action works out the photo's colours, which tint the compilation's page. Until it has a cover, the compilation shows a strip of its months' colours.

Spotify's embed page only lists the first 100 songs of a playlist, so the Action fills in a compilation's song list only when it has fewer than 100 songs; a longer one needs its full list added once by hand (or ask Claude to pull it).

Years start in June (`"yearStarts": 6` in the data file).

## Run it on your computer

```
python -m http.server
```

Then open http://localhost:8000. The page loads `data/playlists.json`, so opening `index.html` straight from disk won't work.

To refresh the data by hand:

```
pip install pillow
python tools/refresh.py
```

## Make your own

Fork the repo, replace the months in `data/playlists.json` with your playlists (a `key` and links are enough), change `owner` and `links`, edit the title and the line under it in `index.html`, delete `covers/` and the `cover` lines (or use your own photos), swap in your own `og.jpg` and icons, run the refresh, and turn on GitHub Pages (Settings → Pages → Deploy from branch → `main`, `/`).

## Stats

Visits are counted with GoatCounter (no cookies, nothing that identifies a visitor), using its own count.js served from this repo rather than loaded from GoatCounter. It counts page views, month pages opened, plays per month and per song, which app people leave for, how often Surprise me is used and which month it lands on, which records get put on from the crate, how people send a song for next month (Instagram or email), how often people switch to the full calendar, skip the crate, take the link from the turntable down to the crate (and back to it after putting a record on), or open the liner notes, app installs per platform (Android when Chrome installs it, iPhone the first time it's opened from the home screen), whether the app note was shown, tapped or dismissed, and which colours people pick. It only runs on somehippie.github.io; a copy of this repo counts nothing until you set your own account in the stats lines at the top of index.html. To leave your own visits out, open the site once with #toggle-goatcounter at the end of the address on each of your browsers.

## Versions

| Version | Date | What changed |
|---|---|---|
| v1 | Nov 25, 2026 | The calendar of covers |
| v2 | Nov 27, 2026 | Each year pressed as a record you play by its grooves |
| v3 | Dec 6, 2026 | The app note for regulars, in place of Chrome's install pop-up |
| v4 | Dec 13, 2026 | A record that asks to be played: the sticker, grooves that light up while the label shows each month's cover, Surprise me, records that slide out of their sleeves, and swiping between months |
| v5 | Dec 13, 2026 | The record crate: every month standing in a bin that you flip through by scrolling, and Put it on, which flies a record up onto the turntable. Then three themes: Light, Dusk (the purple, where everyone starts) and Dark; swiping down to pull records toward you on phones, Skip the crate, the liner notes folded into a drop-down, a crate that catches a flick on the way down, and Back to the crate after Put it on |
| v6 | Dec 14, 2026 | A design pass: themes that spread out from the button you pick them with, the turntable as the first screen on laptops, the player bar in the colours of what's playing, the tab saying what's on, a bare platter while the records load, buttons that give when pressed, and the song request as the end of the page |
| v6.1 | Dec 14, 2026 | On phones the crate shows how to dig (a finger pulls the front record toward you and "Swipe down" turns sticker yellow), a flick lands on the crate and stays there, and heading on past without flipping a record it holds you once. Then a "flip through" sticker on the crate on every visit, whose little record keeps tipping until you flip one, and every visit starts at the crate (See them all lasts for that visit, with a proper Back to the crate button on the wall) |
| v6.2 | Dec 14, 2026 | The crate turned around to go with the page: it starts at the back on Midyears 25'26 and scrolling down, on phones and laptops alike, stands each month up in front until the newest is at the front. A flick or a fast spin of the wheel lands on its first record and again on its last, and the next one carries on, so it can't be scrolled past by accident. The finger, the hold and "Swipe down" are gone; the sticker's little record now stands up. Then fixes: the record that's playing no longer shows in the crate before its sleeve has stood up, and tapping the flip through sticker stands up the next month (it looked like a button but opened the record under it). Every record behind the front now shows its title on a small tab, and the playing record peeks out only a little, at the front, so it no longer covers the records behind |
| v6.3 | Dec 15, 2026 | Put it on the record on every month's page: the page closes and its record flies onto the turntable and plays. The front record shows its title too, the spinning record peeks out a little higher, and the titles are placed for the whole crate at once so none is covered |
| v6.4 | Dec 19, 2026 | The crate starts close up on Midyears 25'26, filling the room its stack will take, and pulls back as the records behind fill in, so its start no longer opens on empty space |
| v6.5 | Dec 20, 2026 | "or email it" beside Send it to @somehippie at the end of the page: the mail app opens with "Song for" next month as the subject and blanks for the song, the artist and a link. On phones the crate rises to meet its heading at the start instead of the heading coming down to it, so there's no gap above Dig through the crate |
| v6.6 | Dec 22, 2026 | Calmer month pages: Share moves up into the top bar, where it stays while you scroll the songs, and on phones the four ways to listen make an even two by two block, so the songs start higher |
| v6.7 | Dec 22, 2026 | The record for the year still going wears its newest month's cover on the label, and tapping the label plays that month, until the year-end playlist takes its place. Next month's dashed ring is gone, so every groove on the record plays |
| v6.8 | Dec 22, 2026 | Each song's YouTube icon opens that song inside the month's YouTube playlist instead of a search; the refresh reads the YouTube playlists to keep those links right. See them all shows the real covers instead of their colours in squares |

## Notes

Song lists come from Spotify's public embed pages, which list the first 100 songs of a playlist; the embedded players always have the full playlist. A YouTube playlist can be set not to play on other sites, and when one is, its YouTube button opens YouTube instead.

Music, artwork and trademarks belong to their owners. This site links to and embeds Spotify and YouTube, and links each song to its song.link page for other apps; it doesn't host any audio.

The code is under [Apache 2.0](LICENSE): use it, change it, share it or sell it. If you pass on your own version, include the [LICENSE](LICENSE) and the [NOTICE](NOTICE), which credits me, Paolo Bonaccorsi, and say in any file you changed that you changed it. The photo in `covers/` is mine and isn't part of that license. Archivo is by Omnibus-Type and comes with its own license in `fonts/OFL.txt`, and `count.js` is GoatCounter's, under the ISC license.
