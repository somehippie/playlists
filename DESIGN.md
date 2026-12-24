# Design notes

Monthly Rotation is a calendar of monthly playlists. This file explains how the site looks and why, so anyone forking it knows what each choice is for and what it's safe to change.

The current design went live in November 2026. It was designed and built with Claude Opus 5.5. The first design is commit `33ca4a5`, if you want to compare.

## The idea

Each year is pressed as one record. It has twelve grooves, one per month, with June at the rim and May by the label, the way a record plays from the edge inward. Each groove is coloured from that month's playlist cover: `tools/refresh.py` keeps an 8 by 8 grid of colours for every cover, and the page reads that grid around a circle to colour the groove. The record shows the year's music before you read a single title. While a year is still going, its months share the whole record, so each groove is wide and easy to tap; the grooves narrow as months are added, until all twelve are there.

The year-end playlist is the record's centre label. A year that's still going wears its newest month's cover until its year-end playlist exists: that month is the innermost groove, so the label carries on from it, and the first record anyone sees opens on the latest playlist. The label changes by itself when a new month arrives. Only months that exist get a groove, so every part of the record that lights up also plays; the month that's coming next is named in the crate and the calendar ("Up next").

Below the record, every month stands in a crate, newest at the front, the way records stand in a shop's bin, and scrolling down stands them up one by one, oldest first (see The crate, below). "See them all" swaps the crate for the wall: every month as a sleeve, newest year first, then its seasons and months, newest first. The record and the crate are for browsing and playing; the wall is the precise view. On the wall, each sleeve wears the month's real cover (the 8 by 8 squares of its colours only stand in for a cover that can't load) and holds its month's record, cut from the cover's colours: point at a sleeve (or tap it, a beat before its page opens) and the record slides out, and the record of whatever is playing stays half out on the wall, turning while it plays. The right-hand sleeve of each season lets its record out to the left, so the edge of a phone screen never cuts it off. Each season's name carries a small sun, leaf, snowflake or sprout, and Up next counts the days until the next month starts.

## Using the turntable

| You do | What happens |
|---|---|
| Touch or point at the record | The groove under your finger or pointer lights up in its own colours, and the record's label turns into that month: its cover, its name and how many songs it has. |
| Slide a finger across the record | The label flips through the months' covers as you cross each groove, with a small tick on Android phones; lift to preview the month you stop on. A swipe up or down still scrolls the page |
| Drag the arm | It follows your pointer around its pivot and settles on the nearest month. The month under the needle shows next to the record and on its label |
| Tap a groove | The needle moves there, the groove flashes, and that month plays. Tap the groove that's playing to pause it, and again to carry on |
| Surprise me | The record spins up, the arm sweeps across the grooves naming each month it passes, and the needle drops on a random month and plays it, switching records if it has to |
| Tap the label | That year's year-end playlist plays, or the newest month on a year that's still going, whose groove lights up too |
| Tap the arm | The month it's on plays |
| Arrow keys on the arm | Move one month at a time. Home and End jump to the first and last month. Enter plays the month |
| Play | Plays the month under the needle in the player bar, and turns into Pause while that month plays. See the playlist opens its page with every song. Drop the needle on another groove while it plays and that month starts |
| Records | Switches between years |
| Open a month anywhere on the page | The turntable moves to that month, so it always shows what you last looked at |

## Pointing at the record, and saying what's on it

A record isn't an obvious button, so the line above the catalogue number does two jobs. While nothing is playing it says "Click a groove to play that month" ("Tap a groove to preview that month" on touch screens), and on a laptop a hand-drawn arrow runs from those words through the empty space to the record, then nudges at it twice. On phones a smaller hand-drawn arrow under the record bobs three times. Once something plays, the same line says what's on the record: three small bars that move while music plays and stand still when it's paused, then "Now playing" or "Paused", naming the playlist when it isn't the month under the needle. Pointing at a groove changes the line to what a click will do: play that month, or pause or resume the one that's playing. On phones and small tablets the year switch sits above the record, like tabs, so the hint is right under the record and its arrow points into the grooves rather than at the year chips.

The record also asks for itself. When it lands, a light runs through its grooves from the rim inward, a month at a time, ending where the needle drops, so the rings read as separate months before anyone reads a word. A record nobody has played with on that device wears a round sticker in the sticker yellow, like the hype stickers on shrink-wrapped records: "tap a groove" ("click a groove" on laptops). It peels off the first time the record is used (a groove, the arm, its keys or Surprise me) and stays off on that device; if music starts from somewhere else first, it steps aside for that visit only. The month you're pointing at shows on the record's own label, its cover with its name and size, so nothing has to cover the grooves while you look through them.

| Principle | Where it comes from | What it changed here |
|---|---|---|
| Interactive things need visible signifiers; weak ones make people hunt | Don Norman; Nielsen Norman Group's eye-tracking studies of flat design | The arrow and the instruction, the sticker on the record itself, and the groove that lights up under the pointer or finger |
| Direct manipulation: show the object, answer every movement at once, keep actions easy to take back | Ben Shneiderman, 1983 | The lit groove and the label follow a finger or pointer across the record; nothing plays until you lift or click |
| A hand-drawn arrow pointing at a target holds attention on it longest | CXL's eye-tracking study of visual cues | The arrow is hand-drawn and points straight at the grooves |
| Instructional overlays get dismissed and cover what they explain | Nielsen Norman Group on coach marks and instructional overlays | No overlay, no dimming, nothing to close; the hint sits in the page and steps aside once you're on the record or music is playing, and the sticker comes off by itself once the record has been used |
| Feedforward: show what an action will do before you do it | Djajadiningrat and colleagues, 2002; Vermeulen and colleagues, CHI 2013 | "Click to play Oct'26", "Click to pause", and the Play button turning into Pause |
| Visibility of system status | Jakob Nielsen's first usability heuristic | The now-playing line, a record that turns only while its own music plays, and the needle following what's playing |
| Moving parts that start on their own stop within five seconds; motion a person starts can run while it's useful | WCAG 2.2.2 Pause, Stop, Hide | The arrow draws once in under a second and nudges twice, the light runs through the grooves once, the sticker lands once and the phone arrow bobs three times, all within about four seconds of the record landing; the bars and the record move only after you press play and stop when you pause |
| Status changes are announced without moving focus | WCAG 4.1.3 Status Messages | "Now playing Nov'26" and "Paused Nov'26" are read out politely by screen readers; hover text isn't |
| Instructions name the control instead of relying on shape or position | WCAG 1.3.3 Sensory Characteristics | The words say "groove", so they work without seeing the arrow |
| Follow the conventions people already know | Music apps' moving bars for what's playing | The bars, which stand still when paused, as in phone music players |

Each month's page (and each year-end playlist's) has the same pair without the record: a yellow Play that plays the whole playlist and turns into Pause while it's playing, and under it the moving bars with "Now playing" or "Paused", naming the song when a single song from that month is the one playing. YouTube stays the second button.

On phones and tablets Spotify's player only plays 30-second previews (full songs in an embed need a desktop browser signed in to Spotify), and YouTube's player is small and full of ads, while most visitors arrive from Instagram on a phone. So touch screens get the apps first: each month's page leads with "Open in Spotify" and "Open in YouTube", and under them sit the two ways to listen on the site, "Put it on the record" and "Preview here", with "Previewing" in the line under them. The four make an even two by two block, in halves like the pairs under the turntable and the crate, so they read as one set of choices rather than a stack of different buttons (on the very narrowest phones they stand in one column). On the record, the yellow button reads Preview and the hint says "Tap a groove to preview it". Laptops and desktops keep Play, with full songs on the page.

Every month's page also has "Put it on the record" (beside Preview here on phones, after Play on laptops), outlined and tinted in the sticker yellow so it reads as a cousin of the yellow buttons: the page closes and the record flies from its cover up onto the turntable, which plays it, the same trip as Put it on in the crate. The link under the turntable then reads Back to the crate and goes to that month's record. On a month that's already playing, the button just takes you up to the turntable without starting it over.

On phones Spotify's player also waits for a tap inside it before it plays anything, so after three seconds the line under Preview here says "Tap play in the player below ↓" instead of a spinner that never ends, and the player bar hops twice with a yellow ring so the eye goes straight to it.

Under the buttons, one row links to other months: the same month a year earlier (and later). The month still being built adds Last month first in that row, pointing to the month just finished, so there's a full playlist to listen to while this one fills up.

Share sits in the page's top bar, beside the arrows, with its word as well as its icon, so it's there from the first moment and stays in reach however far down the songs you are. It opens the phone's or computer's own share sheet (which has Copy in it); where a browser has no share sheet, the button reads Copy link, copies it and says "Link copied". The link is the plain address of the month (…/playlists/#nov-26), so it opens the same page on any phone or computer.

Tapping a song's title plays that song in the player bar, the same as its number (full songs on laptops, previews on phones). Leaving for an app is always a separate, labelled choice: Open in Spotify for the month, or the song's YouTube and song.link icons.

On phones the month's cover sits beside its title instead of above it, so Open in Spotify and Open in YouTube are on screen as soon as the page opens, even with the player bar up.

Month pages flip like records in a crate. On touch screens a sideways swipe goes to the month before or after (the first month page you open shifts once to show it can), and on laptops the arrow keys and the arrows in the bar do the same; either way the page slides the way it went.

## The crate

Below the turntable, every month's sleeve stands in a black bin, the way records stand in a record shop: the newest at the front, and each year's year-end playlist at the back of that year. You meet them oldest first. The crate starts at the back, with Midyears 25'26 standing on its own, and every scroll down stands the next month up in front of it, until the newest is at the front. Scrolling the page and flipping the records go the same way on phones and laptops, so the page never changes direction under your finger, and you get to the crate and out of it by scrolling the way you always do. It's drawn with CSS 3D transforms: each sleeve is a square standing on the floor of the bin, the ones further back stand a little higher and sit in a little more shadow, and each leans its own small way, so the stack looks handled rather than stamped out. The section stays on screen while you scroll through it and lets go at either end. The crate starts close up, so Midyears 25'26 fills the space the stack will take, and pulls back to its usual size as the records behind it fill in (on phones the crate and the record's name and buttons under it also start higher, risen to meet the heading, so the room left over sits at the bottom of the screen, out of the way, instead of above the heading, and they settle into place as the stack fills); with reduced motion it stays at its usual size.

| You do | What happens |
|---|---|
| Scroll down (phones and laptops) | The next month rises from the front of the bin and stands up in front, lifted a little, the way you'd pull a record up to look at it; scroll back up and it lies back down. One click of the mouse wheel is one record, a swipe on a phone a record or two, and records settle at the front when you stop. The count under the crate runs from 1 to 20, oldest to newest. On Android each record gives a small tick |
| Flick down the page, or spin the wheel fast | It lands on the crate's first record. Once the page is coasting toward the crate and near enough, it carries on at the speed it was going and slows to a stop exactly there, then stays still until a finger lands (or the wheel goes quiet), so a long fling can't carry on afterwards. The next flick riffles through the records, and the crate stops you the same way on its last record, the newest. A flick that your finger itself carries just over the crate's start or past its last record lands there too, easing back the way a list bounces back at its end. The flick after that carries on down the page. Dragging, scrolling slowly and coming back up go straight through, so nobody gets stuck in it |
| Skip the crate | Takes you straight past it to the liner notes. The crate holds still while the page moves on |
| Back to the crate | Shows just above the player once a record you put on lands, and goes away when you're back at the crate. It takes you to the record you put on, and the crate riffles to it on the way |
| Tap or click a record further back | It comes to the front. A divider's tab brings its record to the front |
| Point at a record further back (laptops) | It lifts out of the stack and shows its name |
| Tap or click the front record, or See the playlist | Its page opens, growing out of the sleeve where the browser can. Flip to another month on that page, close it, and the crate is on that month |
| Put it on | The record slides out of its sleeve and flies up onto the turntable as the page scrolls up to it; the needle drops on its groove and it plays (previews on phones). A year-end playlist lands on its year's record and plays from the label. While the front record is the one playing, the button reads Pause |
| Arrow keys on the front record | Down and right go on to the next, newer record and up and left go back, the same way as scrolling; Page Up and Page Down move five, Home goes to the first record and End to the newest. Enter opens it |
| see them all | Swaps the crate for the wall; the wall's Back to the crate button swaps it back, and so does the link under Play. It lasts for that visit: every visit starts at the crate |

Divider cards in the record label's off-white mark where each season starts, behind its first month, their tabs above the stack with the season's icon, and each year's first record (its year-end playlist, or its first month until there is one) carries a tab with the year in the big condensed numerals. The newest month wears the yellow "latest" sticker, the front of the bin carries Up next on a white price sticker, and a round yellow "flip through" sticker is slapped across the bin's lip on every visit: its little crate's front record stands up every couple of seconds while it's on screen, the same move the real records make, and it peels off once you've flipped one. It looks like something to press, so it is one: tapping it stands up the next month, the same as a scroll. The record that's playing peeks out of the top of its sleeve, turning, while it's the front record: a sliver, low enough to leave the records behind it in view, and it slides back into its sleeve once you flip past it. Every record from the front back carries its title on a small index tab above its sleeve, in the label off-white of the season tabs, so you can read the stack as you go. The tabs are placed for the whole crate at once, so none is covered by a season or year tab, by the title in front of it, or by its own record's tabs, and while the front record plays, the title just behind it steps up clear of the spinning record. The records stand far enough apart that neighbouring titles never overlap, and the front record's divider stays down when the record is lifted, so only its tab shows. Covers load as records come near the front; until then each sleeve shows its cover's 8 by 8 colours. Long names such as Midyears 25'26 set a little smaller under the crate, so the title always fits one line and the crate never changes size as you flip.

| Principle | Where it comes from | What it changed here |
|---|---|---|
| Use the gesture people already make | Scrolling with a wheel; pulling things toward you on a touch screen | On laptops scrolling is flipping; on phones you pull the front record down toward you, and it moves with your finger rather than against it |
| Settle on whole things | Scroll snapping, as in photo carousels | Records come to rest at the front, so there's always one record to act on |
| Direct manipulation, easy to take back | Ben Shneiderman, 1983 | Scroll back and the records stand back up; nothing plays until you put one on |
| Show where something goes | Feedforward, as above | "Put it on" says where the record is going, and the record goes there |
| Motion from interaction can be turned off | WCAG 2.3.3 Animation from Interactions | With reduced motion the page starts on the wall; in the crate, records change without rising, nothing steers the page, and Put it on goes straight to the turntable |

## Liner notes

Search, songs per month and the artists on repeat fold away below the crate, named for the notes on the back of a record sleeve: the page is the record player and the crate, and the facts are there for whoever wants them. Closed, they're a divider card with a folder tab, like the crate's dividers, that shows a little of what's inside: a question from the data whose answer is inside ("Which artist turned up in 6 of 19 months?"), a small bar chart of every month striped with its cover colours, the totals, and Read the liner notes. The first time the card comes into view its bars bounce once like a level meter, and on laptops they bounce while you point at it. It's a plain details element, so it opens with a tap, Enter or Space and tells screen readers whether it's open; the button's arrow turns over and its label becomes Close the liner notes, and the sections settle in with a short drop. With reduced motion nothing bounces or drops. Pressing / anywhere opens it and puts you in search. It starts closed on every visit.

## Around the music

| Where | What it does |
|---|---|
| The first screen on laptops | The turntable fills it, centred, and the crate is the next screen, so each is a scene of its own |
| Before the records arrive | The turntable shows a bare platter with its spindle and the arm at rest; the buttons and the hint wait until there's a record to play. The records start downloading while the rest of the page is still arriving |
| The player bar | Its top edge wears the colours of what's playing, the same stripes as that month's bar in the liner notes, so the bar says which record is on |
| The browser tab | Reads ▶ and the month (or song) while it plays, so it's easy to find among other tabs, and goes back to the site's name when it stops |
| Under Play and See the playlist | Dig through the crate takes you down to its first record; once you've put a record on, it reads Back to the crate and takes you back to that record. From the wall it brings the crate back first |
| The end of the page | Asks "Got a song for next month?" in the heading type, with a button that goes to Instagram and a quiet "or email it" beside it, then the credits and the date the playlists were last updated. Instagram is the way in, so email is a plain text link in the footer's grey rather than a second button. It opens the visitor's mail app with "Song for" and next month as the subject (Song for Jan'27, worked out at each tap or click by the visitor's own calendar, so a page left open past the 1st still names the right month) and blanks for the song, the artist and a link, so the songs arrive in one shape and a mail filter can sort them. The address is put together in the script and never written whole in the page or the repo, which keeps it from address harvesters that read pages and code |

## Every song, on any app

Spotify and YouTube stay the two playlist buttons, because they cover most listeners. Each song row then ends with two small links after its length:

| Mark | Opens |
|---|---|
| Red YouTube mark | The song inside that month's YouTube playlist, which carries on from there (in the YouTube app on phones that have it). A song that isn't in the YouTube playlist yet opens a YouTube search for it |
| Four squares, in the muted text colour | The song's song.link page, which lists it on every other app that has it, such as Tidal, Amazon Music, Deezer and Pandora |

Four squares are the usual mark for apps. They're drawn as outlines in the muted colour, so a row still reads title first, then YouTube, then everything else. Both links have a 44 pixel target, a screen reader label ("Find … on other apps") and a tooltip. Phones have no tooltips, so a key above the first song puts "Tidal and more" beside the same four squares, right over the column it explains; the tooltip says the same. The link is built from the Spotify song ID (song.link/s/ followed by the ID), so it needs no account or key, and nothing loads from song.link until someone taps it.

## The app note

The site can be installed like an app (its manifest gives it a name, an icon and a full-screen window). Chrome on Android offers that with its own pop-up the moment the site qualifies, which reads like an ad on a first visit. v3 holds that pop-up back and offers the app in the page instead, to people who keep coming back.

| Principle | Where it comes from | What it changed here |
|---|---|---|
| Don't ask for an install before people have got something out of the site | web.dev, "Patterns for promoting PWA installation"; Nielsen Norman Group on popups shown too early | The note shows on a third day of visiting, or a second day after playing something; never on a first visit |
| Promote it in the page, not over it | web.dev's install patterns; Google Search's guidance on intrusive interstitials on phones | The note sits under the profile links and pushes nothing off screen; no overlay, no dimming |
| One no is enough | Nielsen Norman Group on popups that keep coming back | One tap on the cross hides it for good in that browser |
| Use each platform's own way in | Chrome's install prompt; iOS has no install prompt a page can call | Android's button opens Chrome's own install dialog; on iPhone the note says "Tap Share, then Add to Home Screen", with the Share icon people know from their phone |
| Keep the motion where the music is | This page's motion rule | The note appears and goes without animation |

The note uses the app's own icon, so people see what will land on their home screen, and keeps to one sentence plus the how-to, so it stays a small note rather than a banner. It's hidden inside the installed app, in in-app browsers that can't install (Instagram, Facebook and the like), and on desktops. `?app-note` on the address shows it straight away for a preview.

## Research behind it

| Looked at | What stood out | What the design took |
|---|---|---|
| Spotify Wrapped 2025 | Built around physical media: mixtapes, CDs, scrapbooks, mostly black and white with colour from covers | A physical object as the main picture; colour comes only from covers |
| Streaming apps generally | Headers tinted with colour taken from the album art | Groove colours and the month page tint both come from each cover |
| Apple Music Replay | Monthly recaps, and songs that come back into your rotation | The year-earlier and year-later links on every month, and "also in" marks on songs that came back |
| NTS | Archives named by month, installable as an app | Month names as titles, the app manifest |
| Bandcamp | A page for every album | Every month and year-end playlist has its own link, like `#nov-26` |
| Massimo Vignelli's Stendig calendar (1966) | A calendar as a graphic object, with huge numerals | The huge condensed year numbers |
| Factory Records catalogue numbers | Numbers as identity | Each month's catalogue number, No. 1 onward |
| White-label test pressings and price stickers | Record-shop vernacular | The plain label for an unfinished year, the yellow "latest" sticker, Up next on the crate |
| Record shop bins | Records stand in bins, divider cards with tabs mark the sections, and you go through them one at a time | The crate, flipped by scrolling, with tabs for seasons and years |
| Radial timeline studies | Circles suit things that repeat yearly but are harder to read precisely than a line | The record is for browsing; exact comparisons stay in the grid and the bar chart |
| Teenage Engineering hardware | Monochrome instruments with one accent colour | A black and grey deck with one yellow accent |
| Monthly playlist culture | People treat monthly playlists as a diary and revisit the same month years later | The year-earlier and year-later links on every month |

## Colour

The page stays neutral so the covers supply the colour. There are three themes, picked with the sun, sunset and moon next to the profile links: Dusk, the violet, is where everyone starts, because it's the site's own look and covers glow on it; Light is plain white for bright rooms and people who read better on light; Dark is near black for phones with OLED screens and late nights. The pick is remembered on that device. On Dark the records and the front of the crate get a fine light rim, so black vinyl doesn't melt into a black page. Vinyl is black in every theme, and so is the crate; the only colour that isn't from a cover is sticker yellow, used for the latest month and the Play and Put it on buttons. Divider cards and the price sticker on the crate are the record label's off-white.

| Token | Light | Dusk | Dark | Used for |
|---|---|---|---|---|
| `--bg` | `#ffffff` | `#16121f` | `#09090a` | Page: white, violet, near black |
| `--ink` | `#000000` | `#f5f2fb` | `#f4f4f5` | Text and heavy rules |
| `--mute` | `#5a5a60` | `#aba4bc` | `#a1a1a9` | Secondary text |
| `--line` | `#dcdcd6` | `#2e2840` | `#26262a` | Hairlines and outlines |
| `--soft` | `#f2f2ee` | `#1f1a2b` | `#121214` | Panels and the player bar |
| `--chip` | `#e9e9e3` | `#2a2338` | `#1c1c1f` | Chips and hover fills |
| `--vinyl` | `#080808` | `#050407` | `#000000` | The record and the crate |
| `--arm` | `#9d9da3` | `#8e889e` | `#8b8b93` | The tonearm |
| `--rim` | none | none | white at 10% | The edge of records and the crate on Dark |
| `--stk` | `#ffe14d` | `#ffe14d` | `#ffe14d` | The sticker: latest month, Play, selected text |
| `--label` | `#f4f3ef` | `#efedf4` | `#eeeeef` | Record labels, the crate's divider cards and price sticker |

## Type

One family, Archivo, self-hosted in `fonts/` under the SIL Open Font License. It's a variable font with weight from 100 to 900 and width from 62% to 125%, and the width does most of the talking.

| Role | Weight | Width | Size |
|---|---|---|---|
| Site title | 850 | 68% | 46 to 86px, so it stays on two lines on big screens |
| Year numbers | 900 | 66% | 60 to 124px |
| Month page titles | 900 | 66% | 64 to 132px |
| Section headings | 850 | 70% | 34 to 60px |
| Month names on sleeves | 800 | 78% | 19px |
| Catalogue numbers | 600 | 118% | 13px |
| Text | 400 | 100% | 16px |

## Motion

There's one moment on load: the record settles, the arm swings from its rest onto the latest month, a light runs through the grooves from the rim to that month, the sticker lands on a record nobody has played yet, and the arrow draws itself toward the record (laptops) or bobs under it (phones). It's all over in about four seconds. After that, motion answers what you do: the groove under a finger or pointer lights up and the label turns into that month, the arm moves quickly when you pick a month, the groove flashes where the needle drops, the sticker peels off, Surprise me spins the record and sweeps the arm, records slide out of their sleeves, records in the crate tip forward as you scroll and lift when you point at them, Put it on flies a record up to the turntable, a theme you pick spreads out from its sun, sunset or moon like the light changing, buttons give a little under a finger or a click, month pages slide when they flip, and on phones the player bar hops when Spotify needs a tap. The one thing that moves on its own is the crate's "flip through" sticker, and only until you've flipped a record: it's there to show what the crate does. The record only turns while music is playing, at 33⅓ rpm, and the light on it stays still the way it would on a real deck; the playing month's record on the wall turns with it. Where the browser supports it, a month page grows out of the sleeve you tapped.

With reduced motion turned on, the page starts on the wall rather than the crate (in the crate, records change without rising, nothing steers the page, and Put it on goes straight to the turntable), the record doesn't turn, the arm doesn't swing, no light runs through the grooves, the stickers and the arrows are simply there (the crate's little record doesn't tip), Surprise me lands without spinning, records come out of their sleeves without sliding, month pages change without sliding, themes change at once, pressed buttons darken instead of giving, the player bar rings without hopping, the playing bars stand still at different heights, and pages open without the morph.

## Accessibility

The arm is a slider for screen readers and keyboards, with month names as its values and a description of its keys; using the keys swaps the line above the catalogue number for a reminder of them. What's playing is announced as a status message. Focus shows as a yellow ring with a dark edge, so it's visible on the record and on the page. Everything the record does is also available from the calendar, the buttons and the links, so nothing depends on dragging. In the crate only the front record is in the tab order, a button named for its month and size; the arrow keys flip through the crate and each new front record is read out. The wall lists every month as a button, for anyone who'd rather see them all. Surprise me is an ordinary button. The sticker and the month on the label are hidden from screen readers, since the instruction line and the arm's values already say the same things.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole site: layout, styles and code |
| `fonts/` | Archivo, self-hosted, with its license |
| `icons/` | The favicon and app icons, a record drawn from the 25'26 covers |
| `manifest.webmanifest` | Lets phones add the site to the home screen |
| `og.jpg` | The picture shown when the link is shared |
