# HIG for watchOS: reviewer's rules

Read from the live pages on 29 December 2026.

(must) and (required) = the page itself says must, never, always or required. "Avoid", "prefer" and "consider" keep the page's own strength; an unmarked line is plain guidance. "General" = a rule for all platforms that applies on the watch because the page adds nothing for watchOS; everything else is watchOS-specific. "(new, month year)" = a recent change. "Reviewer note" = our reading, not Apple's. Paths are under developer.apple.com/design/human-interface-guidelines/.

## What a watch app is
- Aim for glanceable, single-screen interactions finished with a gesture or two; a visit to an app can last less than a minute. [designing-for-watchos]
- Complications, notifications and Siri get used more often than the app itself. [designing-for-watchos]
- The app should work on its own and add detail to its notifications and complications. [designing-for-watchos]
- Keep the navigation hierarchy shallow. [designing-for-watchos]
- Use on-device data to put forward what is relevant now or very soon. [designing-for-watchos]
- Use background colour to carry useful supporting information, and materials to show hierarchy and place. [designing-for-watchos]
- People view the watch from about a foot away and operate it with the other hand, often in motion. [designing-for-watchos]
- Small screens call for brevity in copy. [writing]

## Not available on watchOS
Reviewer note: a design that shows one of these can't be built with system parts, and is probably an iPhone screen shrunk.

| Not supported | Page |
|---|---|
| Tab bars (use a tab view with a page control) | [tab-bars] |
| Segmented controls | [segmented-controls] |
| Steppers | [steppers] |
| Pop-up buttons, pull-down buttons | [pop-up-buttons], [pull-down-buttons] |
| Context menus, edit menus | [context-menus], [edit-menus] |
| Popovers, panels, windows | [popovers], [panels], [windows] |
| Sidebars, disclosure controls, outline views | [sidebars], [disclosure-controls], [outline-views] |
| Collections, boxes | [collections], [boxes] |
| Web views | [web-views] |
| Drag and drop, undo and redo | [drag-and-drop], [undo-and-redo] |
| Dark Mode | [dark-mode] |
| Controls (Control Center style), snippets | [controls], [snippets] |
| Home Screen quick actions, status bars, launch screens | [home-screen-quick-actions], [status-bars], [launching] |
| Full-screen mode (apps already fill the screen) | [going-full-screen] |
| Physical keyboards | [keyboards] |

- For sharing, present the system share sheet with ShareLink. [collaboration-and-sharing]

## Digital Crown
- Since watchOS 10 the Crown is the main way to navigate: anchor navigation to it with vertical lists, tab views and scroll views. [digital-crown]
- Back up every Crown interaction with a touch equivalent. [digital-crown]
- Where a screen has nothing to navigate, consider the Crown for inspecting data, as World Clock does with time. [digital-crown]
- Always answer a turn with visible feedback; without it people assume the Crown does nothing. [digital-crown]
- Match the rate of change to the turning speed; avoid updating so fast that picking a value is hard. [digital-crown]
- Keep the default haptic detents when they suit; turn them off if they fight your animation. For rows of very different heights, linear detents may feel steadier than row-based ones. [digital-crown]
- Apps get no Crown presses: the system reserves them. [digital-crown]
- Crown haptics need Series 4 or later. [playing-haptics]

## Navigation, tab views and page controls
- Prefer vertical pagination for separate, purposeful pages; it works better than horizontal paging or many hierarchy levels. [page-controls]
- Consider limiting each page to one screen height. Use variable-height pages sparingly and place them after the fixed-height ones where possible. [page-controls], [scroll-views]
- The page indicator sits beside the Crown for vertical tab views and at the bottom for horizontal ones; it turns into a scroll indicator on a long page. [page-controls], [scroll-views]
- General: more than about 10 page dots are hard to count; use another arrangement. Avoid tinting the dots or using more than two different indicator images. [page-controls]
- General: six tabs at most in a tab view, and keep the panes closely related. [tab-views]
- Split view: it shows either the list or the detail, full screen. At launch, open the most relevant detail automatically (by place, time or recent action). [split-views]
- Split view: several detail pages go in a vertical tab view. [split-views]
- Avoid custom gestures that collide with system ones, such as edge swipes. [gestures]
- General: a custom gesture must not be the only way to do something important. [gestures]
- watchOS needs no launch screen. [launching]
- General: launch at once and restore the previous state, including scroll position; people may not wait more than a couple of seconds. [launching]

## Layout
- As a rule, at most three glyph buttons or two text buttons side by side. [layout]
- Full-width text buttons are usually better. Two short-labelled buttons side by side can work if the screen doesn't scroll. [layout]
- Support autorotation in views people may show to someone else, such as a photo or a QR code. [layout]
- General: what matters most goes near the top, on the leading side. [layout]
- General: at larger text sizes, stack side-by-side items and let rows grow taller, so nothing is cropped or overlaps. [layout]
- General: test the smallest and the largest layouts first, with different localisations. [layout]

## Scrolling and lists
- Prefer vertical scrolling. For page-by-page scrolling, use vertically stacked tab views. [scroll-views]
- General: avoid nesting scroll views of the same orientation; hint at more content, for example by letting an item show partly at the edge. [scroll-views]
- Limit the number of rows when possible. For a long list, show the most relevant items and give a way to view more. [lists-and-tables]
- Keep detail views short if you want vertical page-based navigation between list items: a detail view that scrolls breaks it. [lists-and-tables]
- The elliptical list style makes rows roll off a curved edge while scrolling. [lists-and-tables]
- General: keep row text succinct; for long text, list titles only and show the rest in a detail view. [lists-and-tables]

## Buttons
- Inline buttons are capsules, and gain a material effect over the background. [buttons]
- Prefer buttons that span the screen width for primary actions. [buttons]
- If two buttons share a row, give them the same height and use images or short text. [buttons]
- Use the same height for stacked one-line and two-line text buttons as far as possible. [buttons]
- Put corner buttons in a toolbar: the system then moves the title and time and applies Liquid Glass. [buttons]
- Use toolbar buttons for related navigation or for contextual actions on the view's content. [buttons]
- General: hit regions of 44x44 pt or more. [buttons]
- General: one or two prominent buttons per view; show preference by style, not size; don't give a destructive action the primary role. [buttons]
- General: a custom button always needs a press state. [buttons]
- General: start a text label with a verb, in title-style capitalisation. [buttons]

## Toolbars
- Three places only: top leading, top trailing (topBarLeading, topBarTrailing) and the bottom (bottomBar). Buttons there stay visible while content scrolls under them. [toolbars]
- A button in the scroll view (primaryAction) stays hidden until people scroll up. Use it for an important action that isn't the app's main function, like New Message in Mail. [toolbars]
- General: a title under 15 characters, never the app's name. [toolbars]
- General: prefer the standard Back and Close symbols, without the words Back or Close. [toolbars]
- General: one prominent action such as Done, on the trailing side. [toolbars]

## Sheets, alerts and action sheets
- A sheet is always modal: full screen, semitransparent, over blurred and desaturated content. [sheets]
- Use a sheet only when the task needs a custom title or custom content; for important information or a set of choices, consider an alert or an action sheet. [sheets]
- Keep sheets brief and occasional; avoid them as a way to move around the app. [sheets]
- If you change the default dismiss label, prefer an SF Symbol. Avoid a Back button or title-like text in the top leading corner: it reads as hierarchy, and people won't know how to close the sheet. [sheets]
- Keep the default material behind modal sheets; avoid removing or replacing it. [materials]
- General: one sheet at a time; always pair Done with Cancel or Back, and avoid showing all three. [sheets]
- General: always give an obvious way out of a modal; on the watch people look for a toolbar button or swipe down. [modality]
- Action sheet: avoid more than four buttons including Cancel. Cancel is (required), so at most three choices. [action-sheets]
- Action sheet: Cancel goes in the upper-left corner on watchOS, not at the bottom. Destructive choices go at the top in the destructive style. [action-sheets]
- General: an alert has a title, optional text and up to three buttons; there is no text field on watchOS. [alerts]
- General: avoid alerts that only inform, that appear at launch, or that guard common undoable actions. Titles of two lines at most; button titles of one or two words. [alerts]

## Input
- Present a text field only when necessary; prefer a list of options. [text-fields]
- The keyboard appears only if the screen is large enough; otherwise people dictate or use Scribble, or type on a nearby paired iPhone. [virtual-keyboards]
- The keyboard type can't be changed; set textContentType(_:) to get useful suggestions. [virtual-keyboards]
- Search takes over the whole screen, and the app returns only after Cancel or Search. [search-fields]
- Pickers are driven by the Crown, in the wheels style, dates and times included. For longer lists use the navigationLink style, which shows a button that opens the list. [pickers]
- A slider has tappable buttons at its sides that step by a fixed amount, shown as plus and minus unless custom glyphs explain it better. [sliders]
- No app settings go in the system Settings app. A few essential options can sit at the end of the main view, or in a More menu. [settings]
- General: choose good defaults, keep options few, and don't duplicate systemwide settings. [settings]

## Double tap
- From watchOS 11, double tap scrolls lists and scroll views and moves between vertical tabs. It performs a primary action on Series 9 and later and Ultra 2 and later. [gestures]
- Avoid a primary action where the view has a list, a scroll view or vertical tabs: it conflicts with that navigation. [gestures]
- In a view that doesn't scroll, make the most-used button the primary action (handGestureShortcut(_:isEnabled:)). [gestures]
- A widget or Live Activity in the Smart Stack can also have a primary toggle or button. [gestures]
- In a notification, double tap runs the first nondestructive action, so consider listing the most-used one first. [notifications]

## Action button
- Each action label: a verb in the present tense, title-style capitals, no articles or prepositions, three words at most. [action-button]
- Offer no shortcut that only opens the app. [action-button]
- Consider a second press that follows logically from the first; think hard before adding more. [action-button]
- Prefer not to use a later press to stop the main task; put stopping in the interface. [action-button]
- Pressing the Action and side buttons together pauses the current function, except where pausing is dangerous, as in a dive. [action-button]

## Always On
- When the wrist drops, the system dims the display and keeps showing the app if it is frontmost or in a background session. [always-on]
- Hide sensitive information such as balances and health data. [always-on]
- Keep important content legible and dim the rest; consider removing rich images, large colour areas and row backgrounds. [always-on]
- Keep the layout stable: prefer showing a control as unavailable to removing it, and update rarely and subtly. [always-on]
- Bring motion smoothly to rest; don't cut it off. [always-on]

## Loading, progress and feedback
- Avoid an indeterminate progress indicator; tell people they will get a notification when the work finishes. [feedback]
- Display content at once. If a second or two of loading can't be avoided, an indicator beats a blank screen. [loading]
- Progress indicators are white by default and take a tint colour. [progress-indicators]
- General: prefer determinate progress, don't switch from circle to bar, and avoid vague words such as "loading". [progress-indicators]
- General: aim to give feedback in more than one form (colour, text, sound, haptics). [feedback]

## Haptics
- General: use each system pattern only for its documented meaning. [playing-haptics]

| Haptic | Meaning |
|---|---|
| Notification | something significant needs attention; same as an arriving notification |
| Up / Down | an important value crossed a threshold upwards / downwards |
| Success / Failure | an action worked / failed |
| Retry | it failed, but can be tried again |
| Start / Stop | a timer or activity the person controls began / ended |
| Click | a dial-like tick marking progress at set steps; overuse weakens it, and overlapping clicks confuse |

All rows: [playing-haptics]
- watchOS pairs its built-in haptics with an audible tone. [playing-haptics]
- General: let people turn haptics off, avoid overusing them, and prefer short ones tied to discrete events. [playing-haptics]
- Reviewer note: a wrong quiz answer is Failure or Retry depending on whether the card comes back; using Notification for either breaks the rule above.

## Audio
- Short clips play while the app is in the foreground; longer audio can go on after the wrist drops or the app changes. [playing-audio]
- Recommended encoding: 64 kbps HE-AAC. [playing-audio]
- Consider the system Now Playing view for controlling current or recent audio. [playing-audio]
- General: avoid autoplaying audio without a control to start and stop it; consider a setting that turns all autoplay off. [accessibility]
- General: important information must not be in sound alone; pair audio cues with haptics and visuals. [accessibility]

## Notifications
- General: avoid sensitive details, repeats of the same notification, your app name or icon in the text, and instructions to go and do something in the app. [notifications]
- General: a short title in title-style capitals without end punctuation; body in full sentences; don't truncate it yourself. [notifications]
- General: avoid an action that only opens the app; prefer nondestructive ones; give each a simple icon. [notifications]
- Short look: on screen only while the wrist is raised. Avoid making it the only carrier of important information, and keep anything sensitive out of the title. [notifications]
- Long look structure is fixed: sash at the top (app icon and name), your content, up to four custom actions, then the system's Dismiss button, always last. Only the content area is yours to design. [notifications]
- Long look sash: choose a colour or the blurred style; blurred suits content that opens with a photo. [notifications]
- Long look background: transparent by default. White at 18% opacity matches system notifications; a brand colour is also allowed. [notifications]
- Provide at least a static long look, with its assets bundled in the app; prefer a dynamic one too. The static one is the fallback without a network, or when the iPhone app can't be reached. [notifications]
- Consider a rich long look that makes opening the app unnecessary. [notifications]
- With an iPhone companion, watchOS can supply default looks, and it reuses the iPhone app's registered action types. [notifications]
- iPhone notification settings apply to the watch by default. [managing-notifications]

## Complications
- Show essential, changing data. A static complication is less likely to keep its place on the face. [complications]
- Support every family when possible; where no useful data fits, show an image such as the app icon that still opens the app. [complications]
- Consider several complications per family, each with its own deep link. [complications]
- Choose timeline entries with care: updates per day and stored entries are both limited. [complications]
- Closed ring for a share of a whole; open ring when the minimum and maximum are arbitrary; segmented for fast-changing values. [complications]
- Check tinted mode: the system desaturates images and tints everything one colour. Don't rely on colour alone, and supply another image where the grey version fails. [complications]
- Reviewer note: in the page's corner examples the main value sits in the corner and the curved gauge or text runs on the side nearer the middle of the face.
- From watchOS 10 a rectangular complication may also appear in the Smart Stack: consider adapting it, for example with a background colour that means something. [complications] [widgets]
- Lines generally 2 pt or thicker. [complications]
- Supply static placeholder images for each complication. [complications]
- Hide anything private: others can see the face while Always On is showing. [complications]
- Bezel text beside a circular complication can fill nearly 180 degrees before it truncates. [complications]
- Prefer WidgetKit from watchOS 9; ClockKit is only for older systems. [complications]
- Prefer system date and timer text components: they fit themselves to the space and update on their own. [labels]
- Complications use SF Compact Rounded. [typography]
- Shareable watch faces: show a preview, and offer an alternative for watches that can't use the face. [watch-faces]

Image sizes in pt; assets are @2x, so pixels are double. All rows [complications].

| Family, element | 40mm | 41mm | 44mm | 45/49mm |
|---|---|---|---|---|
| Circular: image | 42x42 | 44.5x44.5 | 47x47 | 50x50 |
| Circular: closed gauge | 27x27 | 28.5x28.5 | 31x31 | 32x32 |
| Circular: open gauge | 11x11 | 11.5x11.5 | 12x12 | 13x13 |
| Circular: stack (not text) | 28x14 | 29.5x15 | 31x16 | 33.5x16.5 |
| Circular XL: image | 120x120 | 127x127 | 132x132 | 143x143 |
| Circular XL: open gauge | 31x31 | 33x33 | 33x33 | 37x37 |
| Circular XL: closed gauge | 77x77 | 81.5x81.5 | 87x87 | 91.5x91.5 |
| Circular XL: stack | 80x40 | 85x42 | 87x44 | 95x48 |
| Corner: circular | 32x32 | 34x34 | 36x36 | 38x38 |
| Corner: gauge, text | 20x20 | 21x21 | 22x22 | 24x24 |
| Rectangular: large image with title | 150x47 | 159x50 | 171x54 | 178.5x56 |
| Rectangular: large image, no title | 162x69 | 171.5x73 | 184x78 | 193x82 |
| Rectangular: standard body, text gauge | 12x12 | 12.5x12.5 | 13.5x13.5 | 14.5x14.5 |
| Inline small: ring | 14x14 | 15x15 | 16x16 | 16.5x16.5 |
| Inline small: square | 22x22 | 23.5x23.5 | 25x25 | 26x26 |
| Inline large: flat | 10-22x10 | 10.5-23.5x10.5 | N/A | 12-26x12 |

- Circular, corner and circular XL images get a circular mask from the system; rectangular large images get a 4 pt corner radius. [complications]

| Default text (SwiftUI) | Weight | 40mm | 41mm | 44mm | 45/49mm |
|---|---|---|---|---|---|
| Circular | Medium | 12 | 12.5 | 13 | 14.5 |
| Circular XL | Medium | 34.5 | 36.5 | 36.5 | 41 |
| Corner | Semibold | 10 | 10.5 | 11 | 12 |
| Rectangular | Medium | 16.5 | 17.5 | 18 | 19.5 |

- All four use the Rounded design. Older templates (circular small, modular small and large, extra large) have their own size tables on the page. [complications]
- Reviewer note: the tables have no column for the current 42mm and 46mm cases; the page's "40mm/42mm" columns predate them. Don't fail a design for a size there.

## Widgets and the Smart Stack
- Accessory circular and rectangular widgets appear as complications and in the Smart Stack; corner and inline only as complications. [widgets]
- Smart Stack widgets are black by default. Provide a background colour that means something, as Stocks does with red and green. [widgets]
- Supply relevance (place, workout and so on) so the system raises the widget at the right time. [widgets]
- Rendering on the watch is full-colour or accented, never vibrant. Accented tints the primary group white and the accent group in the face's colour. [widgets]
- The system may invert colours depending on the face, so add text or icons to anything colour says. [widgets]
- General: text generally 11 pt or larger, as real text, never rasterised. [widgets]
- General: standard margins of 16 pt for most widgets, 11 pt for tight groupings. [widgets]
- General: match content corners to the widget's with ContainerRelativeShape. [widgets]
- General: tapping opens the exact content shown; an inline widget has a single tap target. [widgets]
- General: a widget is not real-time; say when the data was last updated if people check more often than it refreshes. Animations last 2 seconds at most. [widgets]
- General: avoid a widget that only repeats the app icon, and avoid copying the widget's look inside the app. [widgets]

Smart Stack widget and Live Activity size, pt [widgets], [live-activities] (new, Oct 2026)

| 40mm | 41mm | 42mm | 44mm | 45mm | 46mm | 49mm Ultra 1, 2 | 49mm Ultra 3, 4 |
|---|---|---|---|---|---|---|---|
| 152x69.5 | 165x72.5 | 176x72.5 | 173x76.5 | 184x80.5 | 194x80.5 | 191x81.5 | 198x81.5 |

## Live Activities on the watch
- An iPhone Live Activity puts itself first in the Smart Stack, built by default from the compact leading and trailing views. [live-activities]
- Tapping opens the watch app; without one, a full-screen view offers to open the app on the iPhone. [live-activities]
- Consider a custom watch layout: more information, and a button or toggle. [live-activities]
- The same custom layout is used in CarPlay, where controls are switched off: leave buttons out if people may be driving. [live-activities]
- Show progress, controls or significant changes only. [live-activities]
- General: for activities of up to eight hours with a clear start and end. End it at once; it can linger in the Smart Stack for up to four hours, and 15 to 30 minutes is usually enough. [live-activities]
- General: medium weight text or heavier; prefer one interactive element; no ads. [live-activities]

## Typography
- Default text 16 pt, minimum 12 pt, for custom and system fonts. [typography]
- SF Compact is the system font; New York is also available. [typography]
- General: avoid Ultralight, Thin and Light weights; use few typefaces; avoid tight leading on three or more lines. [typography]
- General: use the built-in text styles, so Dynamic Type works; keep truncation low and the hierarchy the same at every size. [typography]
- General: icons that carry meaning grow with the text. [typography]
- Ideally people can enlarge text by at least 140 percent on the watch (200 elsewhere). [accessibility]

| Dynamic Type default | Case sizes |
|---|---|
| Small | 38mm |
| Large | 40mm, 41mm, 42mm |
| xLarge | 44mm, 45mm, 49mm |

Large, the full table (size and leading in pt) [typography]

| Style | Weight | Size | Leading | Emphasized |
|---|---|---|---|---|
| Large Title | Regular | 36 | 38.5 | Bold |
| Title 1 | Regular | 34 | 36.5 | Semibold |
| Title 2 | Regular | 28 | 30.5 | Semibold |
| Title 3 | Regular | 19 | 21.5 | Semibold |
| Headline | Semibold | 16 | 18.5 | Semibold |
| Body | Regular | 16 | 18.5 | Semibold |
| Caption 1 | Regular | 15 | 17.5 | Semibold |
| Caption 2 | Regular | 14 | 16.5 | Semibold |
| Footnote 1 | Regular | 13 | 15.5 | Semibold |
| Footnote 2 | Regular | 12 | 14.5 | Semibold |

Sizes at the other steps, pt; weights as above [typography]

| Style | xS | S | L | xL | xxL | xxxL | AX1 | AX2 | AX3 |
|---|---|---|---|---|---|---|---|---|---|
| Large Title | 30 | 32 | 36 | 40 | 41 | 42 | 44 | 45 | 46 |
| Title 1 | 28 | 30 | 34 | 38 | 39 | 40 | 42 | 43 | 44 |
| Title 2 | 24 | 26 | 28 | 30 | 31 | 32 | 34 | 35 | 36 |
| Title 3 | 17 | 18 | 19 | 20 | 21 | 22 | 24 | 25 | 26 |
| Headline, Body | 14 | 15 | 16 | 17 | 18 | 19 | 21 | 22 | 23 |
| Caption 1 | 13 | 14 | 15 | 16 | 17 | 18 | 18 | 19 | 20 |
| Caption 2 | 12 | 13 | 14 | 15 | 16 | 17 | 17 | 18 | 19 |
| Footnote 1 | 11 | 12 | 13 | 14 | 15 | 16 | 16 | 17 | 18 |
| Footnote 2 | 10 | 11 | 12 | 13 | 14 | 15 | 15 | 16 | 17 |

- The watch stops at AX3; there is no AX4 or AX5. [typography]
- Reviewer note: the tables have no Medium step, and don't say which default 46mm uses. System styles drop under 12 pt at xSmall and Small, so apply the 12 pt minimum at the case's default size.

## Accessibility and hit targets
- Controls: 44x44 pt by default, 28x28 pt minimum. [accessibility]
- General: about 12 pt of padding around controls with a bezel, about 24 pt around ones without. [accessibility]
- General: contrast of 4.5:1 for text up to 17 pt, 3:1 for 18 pt or for bold; otherwise at least meet it when Increase Contrast is on. [accessibility]
- Reviewer note: most watch text is 17 pt or smaller, so 4.5:1 is the ratio to check unless the text is bold.
- General: never rely on colour alone; label every key element for VoiceOver and leave decorative images out of it. [accessibility], [voiceover]
- General: each swipe or gesture needs an on-screen alternative; avoid multifinger gestures. [accessibility]
- General: avoid views that dismiss themselves on a timer; prefer an explicit action. [accessibility]
- General: with Reduce Motion on, cut automatic and repeating animation, and use fades for slides and zooms. [accessibility]

## Colour, materials and images
- Use background colour when it says something (each Activity ring view has its ring's colour), not as decoration. [color]
- Avoid full-screen background colour in views that stay on screen for long, such as a workout or audio player. [color]
- General: keep Liquid Glass out of the content layer; use it sparingly on custom controls. [materials]
- General: use system colours through the API; don't hard-code their values. [color]
- Bitmaps are @2x only. [images]
- Avoid transparency in images that always sit on one solid colour; complication images and template icons do need it. [images]
- One autoscaling PDF can serve every case: design it for 40mm and 42mm at 2x. It scales to 90% on 38mm, 100% on 40mm and 42mm, 106% on 41mm, 110% on 44mm, 119% on 45mm and 49mm. [images]
- Charts: avoid requiring complex interaction; show the glanceable part and leave the detail to the iPhone app. [charts]
- Maps are static pictures that open Maps when tapped, with five annotations at most; the whole map should fit without scrolling. [maps]

## App icon
- A square 1088x1088 px layered canvas that the system masks to a circle; there are no dark, clear or tinted variants on the watch. [app-icons]
- Provide square, unmasked layers and keep the subject centred, which matters most on round icons. [app-icons]
- Avoid a black background: lighten it so the icon doesn't vanish into the display. [app-icons]
- General: prefer an Icon Composer file to a flat bitmap; from a bitmap the system guesses the layers (new, Oct 2026). [app-icons]
- General: same design on every platform; text only when essential; no photos, UI replicas or Apple hardware; leave highlights, shadows and blurs to the system. [app-icons]

## Workouts and Activity rings
- During a session show only the data and controls that matter: time, distance, calories, lap markers. [workouts]
- Make an active session look distinct; make pause, resume and stop easy to find and tap; signal clearly when it starts and stops. [workouts]
- Use large type and high contrast for people in motion. [workouts]
- End with a summary; discard or ask about sessions of a few seconds. [workouts]
- Say what is still recorded when a sensor can't read, as in water. [workouts]
- Activity rings (must): only Move, Exercise and Stand, for one person, never recoloured, always on black, never as decoration, branding or icon. On the watch there are always three. [activity-rings]
- Activity rings: outer margin (must) be no less than the gap between rings. Ring labels use RGB Move 250 17 79, Exercise 166 255 0, Stand 0 255 246. [activity-rings]
- Don't put rings in notifications or repeat what the Activity app already sends; keep other ring shapes clearly apart from them. [activity-rings]
- Reviewer note: a daily-goal ring in a learning app is legal, but three nested rings in red, green and blue is not.

## Sign-in, purchases, privacy
- Sign in with Apple has one system title on the watch, "Sign in", and its black style is really dark grey, to stand out from the black display. [sign-in-with-apple]
- General: that button is at least as large as the other sign-in options and visible without scrolling; delay sign-in as long as possible. [sign-in-with-apple]
- Use iCloud Keychain sync so people can autofill credentials instead of typing them. [managing-accounts]
- The watch paywall needs the same information as the other versions: name, duration, what is included, localised price, a way to sign in or restore. [apple-in-app-purchase]
- Consider a modal sheet for it: its default Close button leads back to the free content. A custom view needs its own Close or Cancel. [apple-in-app-purchase]
- Say plainly what the subscription does on the watch and what it does elsewhere. [apple-in-app-purchase]
- Compare plans either as one button per plan, each kept with its description, or as a list plus one button whose title follows the choice. [apple-in-app-purchase]
- General: show the total billing price, and say what a free trial costs when it ends. [apple-in-app-purchase]
- General: ask for a permission when its feature is used, not at launch, with a specific full sentence as the reason. [privacy]
- The system location button works on watchOS for one-time access. [privacy]

## Not on the pages
Don't state a number for any of these from the HIG; measure in the simulator or use Apple Design Resources.
- Reviewer note: screen dimensions, safe-area insets, side margins and display corner radii for any watch. The Layout page's change log mentions watch specifications, but the page no longer shows them.
- Reviewer note: heights or corner radii for watch buttons, list rows, toolbars and sheets, and spacing between them (only the general padding figures above).
- Reviewer note: complication sizes and default complication text for the current 42mm and 46mm cases.
- Reviewer note: the default text size for 46mm, and which cases are large enough for the keyboard.
- Reviewer note: sizes, margins or character limits for short and long looks.
- Reviewer note: a maximum row count, a maximum number of pages, an Always On dimming level or update rate, or a number for complication updates per day.

## Where the pages disagree
- Reviewer note: feedback says avoid indeterminate indicators; loading allows one for a wait of a second or two rather than a blank screen. Read together: rarely, briefly, never as the normal state.
- Reviewer note: notifications says a tap can dismiss a long look, while its general advice expects a tap to open the related content. Don't fault a design for either.
- Reviewer note: the general page-controls rule centres the dots at the bottom; on the watch, vertical paging puts them beside the Crown. The watch rule wins.
- Reviewer note: buttons asks for at least 44x44 pt, accessibility allows down to 28x28 pt. Treat 44 as the target and under 28 as a failure.
- Reviewer note: complications gives inline small "flat" at 41mm a height of 21 pt where the pixel figure and the neighbouring sizes point to 10.5 pt; it looks like a slip, so that row is left out above.
- Reviewer note: typography's AX1 Title 2 has a leading of 41 pt on 34 pt text, where most rows add 2.5 pt; probably a slip.
- Reviewer note: typography sets a 12 pt minimum, while the widgets page accepts 11 pt in general and corner complications default to 10 to 12 pt. Hold app screens to 12 pt, and complications to their own table.
