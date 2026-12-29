# HIG for tvOS (Apple TV): reviewer's rules

Read from the live pages on 29 December 2026.

(must) and (required) = the page itself says must, never, always or required. "Avoid", "prefer" and "consider" keep the page's own strength; an unmarked line is plain guidance. "General" = a rule for all platforms that applies on Apple TV because the page adds nothing for tvOS; everything else is tvOS-specific. "(new, month year)" = a recent change; many tvOS pages carry no date. "Reviewer note" = our reading, not Apple's. Paths are under developer.apple.com/design/human-interface-guidelines/.

## What a TV app is
- People sit far away, often 8 feet or more, and may keep interacting while they move about the room. [designing-for-tvos]
- Input is a remote, a game controller, voice, or an app on another device. [designing-for-tvos]
- Build on the focus system: gentle highlight and enlargement tell people where they are and what they can do. [designing-for-tvos]
- Use edge-to-edge artwork, subtle fluid animation and sound, all legible from across the room. [designing-for-tvos]
- A TV is shared: make sign-in easy and rare, and switch profile by itself when the current viewer changes. [designing-for-tvos]
- People expect the TV app, SharePlay, Top Shelf and TV provider accounts to be integrated. [designing-for-tvos]

## Not available on tvOS
Reviewer note: a design that shows one of these can't be built with system parts, and is probably an iPad screen enlarged.

| Not supported | Page |
|---|---|
| Sliders, steppers, gauges | [sliders], [steppers], [gauges] |
| Pop-up buttons, pull-down buttons | [pop-up-buttons], [pull-down-buttons] |
| Popovers, panels, windows, ornaments | [popovers], [panels], [windows], [ornaments] |
| Tab views (tab bars are supported) | [tab-views] |
| Boxes, disclosure controls | [boxes], [disclosure-controls] |
| Outline views, column views, path controls | [outline-views], [column-views], [path-controls] |
| Combo boxes, token fields, colour wells, image wells | [combo-boxes], [token-fields], [color-wells], [image-wells] |
| Rating indicators | [rating-indicators] |
| Web views | [web-views] |
| Edit menus, undo and redo, drag and drop | [edit-menus], [undo-and-redo], [drag-and-drop] |
| The menu bar, Dock menus, status bars | [the-menu-bar], [dock-menus], [status-bars] |
| Full-screen mode (apps already fill the screen) | [going-full-screen] |
| Pointing devices | [pointing-devices] |
| Widgets, Live Activities, controls, snippets | [widgets], [live-activities], [controls], [snippets] |
| App Shortcuts, Home Screen quick actions, App Clips | [app-shortcuts], [home-screen-quick-actions], [app-clips] |
| Share sheets (activity views), collaboration and sharing | [activity-views], [collaboration-and-sharing] |
| Apple Pay, Wallet | [apple-pay], [wallet] |
| Printing, photo editing | [printing], [photo-editing] |
| Augmented reality, nearby interactions, NFC | [augmented-reality], [nearby-interactions], [nfc] |
| HealthKit, workouts, Activity rings | [healthkit], [workouts], [activity-rings] |
| CareKit, ResearchKit, iMessage apps and stickers | [carekit], [researchkit], [imessage-apps-and-stickers] |
| Other devices' features: Always On, Digital Crown, Action button, Camera Control, Apple Pencil, complications, watch faces | [always-on], [digital-crown], [action-button], [camera-control], [apple-pencil-and-scribble], [complications], [watch-faces] |

- These pages do cover tvOS, mostly with general rules only: alerts, action sheets, sheets, context menus, menus, sidebars, toolbars, toggles, progress indicators. [alerts], [action-sheets], [sheets], [context-menus], [menus], [sidebars], [toolbars], [toggles], [progress-indicators]
- Pickers are available through SwiftUI. [pickers]

## Focus
- Every element on screen has to be reachable by focus, with directional movement on a remote, a controller or a keyboard's arrow keys. [focus-and-selection]
- Focusing and choosing are separate: moving focus only highlights, and a press opens or activates. [focus-and-selection]
- Rely on the system's focus effects (parallax, lift, light). Consider a custom effect only if it is absolutely necessary. [focus-and-selection]
- Avoid moving focus without the user's action. The exception: when the focused item disappears during directional navigation, move focus to one of its neighbours. [focus-and-selection]
- Always move focus the same way as the gesture. [remotes]
- Avoid showing focus by colour alone; scale and responsive animation are the main signals. [color]
- Supply artwork sharp enough for the larger, focused size, and check that the enlarged item doesn't crowd its surroundings. [focus-and-selection]
- Leave padding between focusable elements, so that a focused one never covers important information. [layout]
- In a full-screen experience, gestures act on the content and not on focus; a full-screen item shows no focus. [focus-and-selection]
- Avoid a pointer. If the app really requires one, make it highly visible and part of the design; menus still use focus. [focus-and-selection]

Focusable items can have up to five states, and each needs its own look [focus-and-selection]

| State | How the page shows it on a button | Meaning |
|---|---|---|
| Unfocused | translucent background, high-contrast text, small shadow | not reached yet; less prominent |
| Focused | larger, opaque white with a black label, deeper shadow | raised, lit and animated |
| Highlighted | unfocused size, opaque white, a little raised | instant feedback at the press |
| Selected | unfocused size, opaque white, small shadow | chosen or on, such as a filled heart |
| Unavailable | unfocused size, translucent, no shadow, low-contrast text | can't take focus or be chosen |

## Remote
- The Siri Remote is the main input: a clickpad with a touch surface, plus buttons. [remotes]

| Input | In an app | In a game |
|---|---|---|
| Swipe on the touch surface | navigates, moves focus | acts as a directional pad |
| Press the touch surface | activates a control or item, goes deeper | primary button |
| Back | previous screen; from the top level, the Apple TV Home Screen | pauses or resumes; previous screen, main game menu or Home Screen |
| Play/Pause | starts, pauses or resumes media | secondary button; skips an intro video |
| Press and hold Back | Home Screen, from anywhere | Home Screen, from anywhere |
| Swipe up or down at the remote's edge | speeds through long lists | not given |
| Press, then swipe | scrubs through media | not given |

All rows: [remotes]
- Prefer standard gestures for standard actions; don't give a remote control a new meaning outside gameplay. [remotes]
- Back opens the parent of the current screen, in almost all cases. The parent comes from the hierarchy and isn't always the screen seen last. [remotes]
- During gameplay, Back opens a pause menu; pressed again there, it closes the menu and resumes. [remotes]
- Press is deliberate: use it to choose, confirm or start. A light tap suits navigation or extra information only. [remotes]
- Avoid reacting to accidental taps: ignoring taps during live video often works well. [remotes]
- Respond to taps by position (up, down, left, right) only where it is intuitive and discoverable. [remotes]
- Show what a gesture will do, for example a hint of where to swipe down when a thumb rests on the remote. [remotes]
- In the TV app integration, Select steps through an interstitial and Play skips it. [playing-video]
- A connected keyboard's Space key plays and pauses. [playing-video]
- Help text and pictures match the device in hand: no game controller images for someone holding the Siri Remote. [offering-help]
- General: a custom gesture must not be the only way to do something important. [gestures]

## Layout and safe area
- Inset primary content 60 pt from the top and bottom and 80 pt from the sides, against overscan cropping. [layout]
- General: background artwork still runs to the screen edges, under bars and sidebars. [layout]
- General: what matters most goes near the top, on the leading side. [layout]
- Reviewer note: on a 1920x1080 pt canvas the safe area leaves 1760x960 pt. The page gives the insets, not the canvas size.

Grids: horizontal spacing is 40 pt and minimum vertical spacing 100 pt in every one [layout]

| Columns | Unfocused content width |
|---|---|
| 2 | 860 pt |
| 3 | 560 pt |
| 4 | 410 pt |
| 5 | 320 pt |
| 6 | 260 pt |
| 7 | 217 pt |
| 8 | 184 pt |
| 9 | 160 pt |

- Measure spacing between unfocused items, and leave enough that a focused one doesn't overlap its neighbours. [layout]
- A titled row needs extra vertical space: from the row above to the centre of the title, and from the title down to the items. [layout]
- Keep spacing consistent, or it stops looking like a grid. [layout]
- Items cut off at the screen edges show the same width on both sides. [layout]

## Navigation
- Tab bar: height 68 pt, top edge 46 pt below the top of the screen. Neither can be changed. [tab-bars]
- The tab bar is translucent with only the selected tab opaque; under focus the selected tab gains a drop shadow. [tab-bars]
- Too many tabs fade out at the right, and at the left too once the bar scrolls. [tab-bars]
- By default the tab bar scrolls away when the tab holds a single main view; it stays pinned when the tab holds a split view. [tab-bars]
- Pressing Back (the page says Menu) always returns focus to the tab bar at the top. [tab-bars]
- Live-viewing app, tab order: live content, then cloud DVR or other recordings, then the rest. [tab-bars]
- General: tabs navigate and never act; don't disable or hide a tab, explain an empty section instead; use one-word labels where possible. [tab-bars]
- Split view: well suited to filtering, with categories in the primary pane and results in the secondary. [split-views]
- Split view: a third of the width for the primary pane by default; half and half is also possible. [split-views]
- Split view: one title above both panes, not one per pane. Consider centring it over a collection, or placing it above the main view when there is a single one. [split-views]
- Page control: use it for a set of full-screen pages that are peers; extra controls make focus hard to keep between pages. [page-controls]
- General: more than about 10 page dots are hard to count; avoid colouring them. [page-controls]
- Scrolling follows focus: the system keeps the focused item in view, and there are no scroll indicators. [scroll-views]

## Lists, collections and segmented controls
- A focused list row grows slightly and may get rounded corners: check nearby images, and don't mask the corners yourself. [lists-and-tables]
- Segmented control: segments are selected as soon as focus reaches them, without a press. [segmented-controls]
- Avoid focusable elements close to a segmented control. For filtering a screen, consider a split view instead. [segmented-controls]

## Buttons, alerts and modal views
- Controls: 66x66 pt by default, 56x56 pt minimum. [accessibility]
- General: a custom button always needs a press state. [buttons]
- Alert: title, optional text and up to three buttons; no text field on tvOS. [alerts]
- Pressing Back (the page says Menu) cancels an alert. [alerts]
- General: the default button goes at the trailing end of a row or tops a stack, with Cancel opposite. [alerts]
- General: avoid alerts that only inform, that appear at launch, or that guard common undoable actions. [alerts]
- Sheets are always modal. [sheets]
- General: a modal view always needs an obvious way out; on tvOS people look for a button in the main content, not in a toolbar. [modality]
- General: one sheet at a time, and pair Done with Cancel or Back. [sheets]
- Reviewer note: an iOS-style Cancel and Done in a top bar is a sign of a port; put dismissal in the content area, reachable by focus.

## Lockups
A lockup is one focusable unit of content view, header and footer; all three expand together. [lockups]

| Type | Holds | Notes |
|---|---|---|
| Card (TVCardView) | header, footer, content | for ratings and reviews of media |
| Caption button (TVCaptionButtonView) | image or text, with a title and subtitle beneath | tilts with the swipe: up and down in a column, left and right in a row, both in a grid |
| Monogram (TVMonogramContentView) | round picture and name | for cast and crew; prefer a picture to initials |
| Poster (TVPosterView) | image with optional title and subtitle | the text stays hidden until focus |

All rows: [lockups]
- Leave enough room that a focused lockup doesn't overlap or push its neighbours. [lockups]
- Keep widths and heights the same within a row or group. [lockups]

## Text input, search and sign-in
- Minimise typing; gather information with buttons where possible. [text-fields]
- The Siri Remote brings up a linear keyboard; other input devices get a grid keyboard, and the layout adapts. [virtual-keyboards]
- Show the keyboard type that fits the content, such as numbers or email. [text-fields]
- Text views only display text; use a text field for anything editable. [text-views]
- Digit entry view: full screen with its own digit keyboard, for a PIN or similar. Give a title and prompt that say why the digits are needed. [digit-entry-views]
- Always use a secure digit field for sensitive numbers, so that asterisks replace the digits (must). [digit-entry-views]
- Search is a keyboard screen with results beneath it. Offer popular, contextual and recent suggestions to save typing. [search-fields]
- Ask for the least information possible. For more than a little, send people to a website on another device. [managing-accounts]
- Prefer sign-up and sign-in through another device; associated domains let Apple TV suggest credentials, Sign in with Apple included. [managing-accounts]
- For a subscription, send a code to another device instead of asking for details on the TV. [apple-in-app-purchase]
- If an email address is needed, show the email keyboard screen, which lists recent addresses. [managing-accounts]
- Shared account: avoid asking for the profile at every change of user. From tvOS 16 credentials can be shared while each profile stays separate. [managing-accounts]
- TV provider apps: use TV Provider Authentication. Avoid a sign-out option for someone signed in at system level; if one is needed, it leads to Settings > TV Provider. [managing-accounts]
- Never tell people to sign out through the privacy settings (must). [managing-accounts]

## Playing video
- Use the system player. If a custom one is truly needed, model its behaviour on the system's; small differences frustrate people. [playing-video]
- Always show video at its original aspect ratio (must), without letterbox or pillarbox bars baked into the frame. [playing-video]
- By default, video from 2:1 to 2.40:1 fills the screen; 4:3, 16:9 and other ratios up to 2:1, and anything above 2.40:1, are fitted whole. [playing-video]
- Consider a transport control for a playback action such as favouriting, and a custom content tab for information or recommendations. Keep either to a step or two. [playing-video]
- Logos and passive overlays: small, brief and unobtrusive. Prefer translucent SDR graphics to bright opaque ones, because some screens retain images. [playing-video]
- Interactive overlays (quizzes, check-ins): pause the media with a delay of at least 0.5 seconds, and offer a clear way to dismiss and resume. [playing-video]
- People can browse or play while a video runs in Picture in Picture, where supported. [multitasking]
- The system plays audio only when people start it, so alerts and notifications are silent. [playing-audio]
- General: provide captions, subtitles and audio descriptions as the content needs, and respect Dim Flashing Lights. [accessibility]
- General: avoid autoplay without controls to start and stop it. [accessibility]

## Coming from the TV app
- The TV app fades to black and skips your launch screen: show your own black screen at once, then the content. [playing-video]
- Avoid splash screens, detail screens and intro animations before the chosen content. [playing-video]
- Resume where the viewer stopped, automatically; avoid asking whether to resume. [playing-video]
- Switch to the profile named in the request before playback. If none is named, ask before starting. [playing-video]
- Avoid loading screens. For a wait of over two seconds, consider a black screen with a centred spinner and nothing around it. [playing-video]
- On exit, show the detail view of what was playing with an option to resume, or failing that a menu that lists it. [playing-video]

## Live TV
- Put live content first; one tap at most should start playback. [live-viewing-apps]
- After a few seconds of inactivity at launch, consider starting recent or new live content automatically. [launching]
- Mark live items with a badge, symbol or sash, and consider showing how far the programme has got. [live-viewing-apps]
- Keep playback primary and list the other actions in the same order everywhere: Watch, Start Over, Record, Favorite. [live-viewing-apps]
- Channel footer during playback: subtly darkened, with the current channel marked and the guide's categories. The gesture that dismisses it mirrors the one that opens it. [live-viewing-apps]
- Give instant visual feedback when the channel changes. [live-viewing-apps]
- Audio goes on while people browse, and stops when they leave the live tab. [live-viewing-apps]
- Guide (EPG): make the current programme, channel and time easy to spot, and let people browse without leaving what is playing. [live-viewing-apps]
- Compatible remotes: a guide or browse button opens your EPG; page up and page down move through it there, and change the channel during playback. [remotes]
- Cloud DVR: the info panel starts and stops a recording; offer this programme or all future episodes. [live-viewing-apps]

## Launching
- tvOS displays a launch screen, and unlike most tvOS art it is static, not layered. [launching]
- General: make it nearly identical to the first screen, with no text, logo or advertising. [launching]

## Layered images and parallax
- A layered image has two to five layers. The app icon (must) be layered; for other focusable images, Top Shelf included, it is strongly encouraged. [images]
- The parallax effect needs layered images (required). With standard views and focus APIs they get it automatically. [images]
- The background layer (must) be opaque; you get an error otherwise. [images]
- Foreground: main subject and text. Middle: secondary content and shadows. Background: a quiet backdrop. [images]
- Keep the depth subtle; strong 3D looks jarring. [images]
- Keep essential content inside a safe zone: focus scales, moves and crops the layers. [images]
- Preview in Xcode, Parallax Previewer or Parallax Exporter while designing, and on a real TV at the end. [images]
- Bitmaps at @1x and @2x. [images]
- Images fetched from a server at runtime (must) be .lcr files; don't embed those in the app. [images]

## App icon
- Layered, landscape rectangle, 800x480 px. The system rounds the corners, so supply unmasked rectangular layers. [app-icons]
- Two to five layers, added to an image stack in Xcode; Icon Composer is for the other platforms. [app-icons]
- There are no dark, clear or tinted variants on tvOS. [app-icons]
- Keep a safe zone round the content. Its size varies with image size, layer depth and motion, and foreground layers are cropped more. [app-icons]
- Any text goes above the other layers, so that parallax doesn't crop it. [app-icons]
- Colour spaces: sRGB, Gray Gamma 2.2 or Display P3. [app-icons]
- General: same design on every platform; prefer illustrations to photos; no Apple hardware; leave highlights and shadows to the system. [app-icons]

## Top Shelf
- It shows your content above the Dock when your app has focus there: use it to lead straight into new, recommended or half-finished content. [top-shelf]
- Avoid promoting what the person has already bought, rented or watched. [top-shelf]
- Avoid advertisements and prices; consider a price only once someone shows interest. [top-shelf]
- Prefer moving, layered, changing content to a static picture. [top-shelf]
- No full-screen content? Then provide a static fallback image, one at least. The system flips and blurs it to fit 1920 px wide at 16:9. [top-shelf]
- A static image can't take focus: avoid drawing anything that looks like a button. [top-shelf]

| Layout | What it is | Rules |
|---|---|---|
| Carousel actions | full-screen video and images, two buttons (play, More Info) | short title, subtitle optional; suits known content |
| Carousel details | the same plus plot, cast and other data | title near the top; a short phrase may sit above it |
| Sectioned content row | one labelled row of focusable items | enough images to span the screen, and at least one label |
| Scrolling inset banner | near full-width images that advance by themselves until focused | three to eight images; no labels, so text goes in the image and its accessibility label |

All rows: [top-shelf]

Image sizes in pt; @1x pixels are the same number, @2x double [top-shelf]

| Image | Actual | Focused and safe zone | Unfocused |
|---|---|---|---|
| Poster (2:3) | 404x608 | 380x570 | 333x570 |
| Square (1:1) | 608x608 | 570x570 | 500x500 |
| 16:9 | 908x512 | 852x479 | 782x440 |
| Scrolling inset banner | 1940x692 | 1740x620 | 1740x560 |
| Static fallback | 2320x720 | not focusable | not focusable |

- Mixed sizes in one row scale up to the tallest: a 16:9 image becomes 500 px high beside a poster or square. [top-shelf]

## Typography
- Default text 29 pt, minimum 23 pt, for custom and system fonts. [typography]
- SF Pro is the system font; New York is also available. [typography]
- General: avoid Ultralight, Thin and Light weights; use few typefaces; avoid tight leading on three or more lines. [typography]
- General: use the built-in text styles, so that Dynamic Type works; keep truncation low and the hierarchy the same at every size. [typography]

Built-in styles, sizes in pt [typography]

| Style | Weight | Size | Leading | Emphasized | Tracking (pt) |
|---|---|---|---|---|---|
| Title 1 | Medium | 76 | 96 | Bold | +0.07 |
| Title 2 | Medium | 57 | 66 | Bold | not listed |
| Title 3 | Medium | 48 | 56 | Bold | +0.35 |
| Headline | Medium | 38 | 46 | Bold | +0.37 |
| Subtitle 1 | Regular | 38 | 46 | Medium | +0.37 |
| Callout | Medium | 31 | 38 | Bold | +0.39 |
| Body | Medium | 29 | 36 | Bold | +0.40 |
| Caption 1 | Medium | 25 | 32 | Bold | +0.15 |
| Caption 2 | Medium | 23 | 30 | Bold | -0.10 |

- Tracking is for mock-ups only; the running app sets it by itself. [typography]
- Reviewer note: Caption 2 is exactly the minimum, so nothing in a design may be smaller than it. Body is Medium, not Regular as on the iPhone.

## Colour, materials and motion
- Consider a limited palette that goes with the app's logo, so that content leads. [color]
- Test on several brands of HD and 4K TV and with different picture settings. [color]
- tvOS has light and dark appearances. General: respect the system choice and avoid an appearance setting of your own. [dark-mode]
- Liquid Glass appears in navigation, Top Shelf and Control Center; image views and buttons can take it on when focused. [materials]
- General: keep Liquid Glass out of the content layer and use it sparingly on custom controls. [materials]
- General: clear Liquid Glass only over rich media; consider a 35% dark dimming layer if what lies beneath is bright. [materials]

| Standard material | Recommended for |
|---|---|
| ultraThin | full-screen views with a light scheme |
| thin | overlays that partly cover content, light scheme |
| regular | overlays that partly cover content |
| thick | overlays that partly cover content, dark scheme |

All rows: [materials]
- General: with Reduce Motion on, cut automatic and repeating animation, zooming and scaling. [accessibility]

## Accessibility
- General: contrast of 4.5:1 for text up to 17 pt, 3:1 for 18 pt or for bold; otherwise at least meet it when Increase Contrast is on. [accessibility]
- General: contrast no lower than 4.5:1 in either appearance, and strive for 7:1 with custom colours. [dark-mode]
- General: about 12 pt of padding around controls with a bezel, about 24 pt around ones without. [accessibility]
- General: never rely on colour alone; label key elements for VoiceOver and leave decorative images out of it. [accessibility], [voiceover]
- General: avoid views that dismiss themselves on a timer; prefer an explicit action. [accessibility]

## Games, in brief
- Support the remote as well as a controller where possible; every Apple TV has a remote. [game-controls]
- tvOS lets a game require a controller. Check for one at launch and prompt gracefully if it is missing. [game-controls]
- Controller buttons in menus: A activates, B cancels or goes back, shoulders change section, thumbstick or directional pad moves the selection, Menu opens settings or pauses. [game-controls]

| Game Center image, pt (@2x px is double) | Size | Notes |
|---|---|---|
| Achievement | 320x320 | circular mask, diameter 200 |
| Leaderboard | 659x371 | focused 618x348, unfocused 548x309; layered images that animate |
| Dashboard (optional) | 600x180 | logo or word mark, not the app icon |

All rows: [game-center]

## Not on the pages
Don't state a number for any of these from the HIG; measure in the simulator or use Apple Design Resources.
- Reviewer note: the screen's size in points, how much a focused item grows, and shadow or tilt values.
- Reviewer note: the size of the app icon's safe zone, and icon sizes other than 800x480 px (the system scales it down).
- Reviewer note: a size for ordinary posters and lockups outside Top Shelf; "any size" that suits the content is all the page says.
- Reviewer note: heights, corner radii or padding for tvOS buttons and list rows, and a maximum number of tabs.
- Reviewer note: Dynamic Type steps for tvOS. The typography page says tvOS supports Dynamic Type but prints one size table only.

## Where the pages disagree
- Reviewer note: remotes calls the button Back; alerts and tab-bars still call it Menu. We take them for the same button; write Back.
- Reviewer note: remotes sends Back to the parent screen; tab-bars says it always returns focus to the tab bar. Read together: inside a tab's top level it goes to the tab bar first, and deeper down to the parent.
- Reviewer note: buttons asks for 44x44 pt or more and mentions remotes; accessibility gives tvOS 66x66 pt, with 56x56 pt as the minimum. Use the tvOS figures.
- Reviewer note: accessibility lets large text pass at 3:1, which covers every tvOS size; dark-mode wants 4.5:1 at least. Hold text to 4.5:1 and call 3:1 to 4.5:1 a weakness, not a failure.
- Reviewer note: focus-and-selection separates focusing from choosing, but segmented controls select on focus. It is the exception, so never put a costly action in a segment.
- Reviewer note: accessibility warns against autoplay, while launching suggests it for live TV. It is fine if Play/Pause stops it at once.
- Reviewer note: pointing-devices says tvOS isn't supported; designing-for-games lists mouse and trackpad as extra inputs for tvOS games. Outside games, design for focus only.
- Reviewer note: the poster's unfocused size, 333x570 pt, isn't 2:3; 333x500 would be, and would match the page's 500 px row height. Probably a slip: check the Apple template.
- Reviewer note: the banner's focused and unfocused sizes share a width of 1740 pt, though its picture is described as narrower when unfocused. Check the template before faulting a design.
