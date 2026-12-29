# HIG for CarPlay: reviewer's rules

Read from the live pages on 29 December 2026.

(must) and (required) = the page itself says must, never, always or required. "Avoid", "prefer" and "consider" keep the page's own strength; an unmarked line is plain guidance. "General" = a rule from another page that isn't about CarPlay but applies there. "Reviewer note" = our reading, not Apple's. The CarPlay page was last changed in May 2023; widgets and Live Activities got their CarPlay parts in December 2025. Paths are under developer.apple.com/design/human-interface-guidelines/.

## What a CarPlay app is
- It is part of an iPhone app: people install it from the App Store on the iPhone, and its icon shows up on the CarPlay Home screen when the phone is connected. [carplay]
- It is for the driver, while driving: quick tasks, as little interaction as possible. [carplay]
- The interface is made of system templates chosen by type of app. You supply the content; iOS draws it. [carplay]
- The system handles screen resolutions and input hardware (touchscreen, knob, touch pad), so there is no layout to adapt. [carplay]
- Reviewer note: a custom-drawn CarPlay screen in a mock-up is a finding. Ask which template it is; the template list is in Apple's CarPlay Developer Guide, not in the HIG.
- CarPlay audio and video apps also run on Apple HomeView without changes. [carplay]

## Which apps are accepted
- The page names audio, communication and navigation as examples of app types ("such as"). Its introduction speaks of directions, calls, messages and music; video apps come up once, in the HomeView note. [carplay]
- Reviewer note: it gives no full list of accepted types, says nothing about an entitlement or Apple's approval, and refers to the CarPlay Developer Guide for the types. Don't cite the HIG for either point; check the guide before promising a CarPlay app.
- Reviewer note: an app that fits no type can still appear in the car through a widget or a Live Activity (below), without being a CarPlay app.

## The connected iPhone
- Eliminate interaction with the app on the iPhone while CarPlay is active; everything happens on the car's controls and display. [carplay]
- Any setup on the iPhone has to be finished before the car moves. [carplay]
- A phone that needs input must never shut people out of CarPlay (must): it may be in a bag or in the boot. A problem there can wait until the car stops. [carplay]
- Every feature has to work with the iPhone locked. [carplay]
- Report errors in CarPlay, clearly, and only when absolutely necessary. [carplay]
- Never send people to the iPhone to read or fix an error (must). [carplay]
- Reviewer note: check sign-in, permissions, paywalls and downloads with the phone locked; these are the usual ways to break the rules above.

## Layout and content
- Show useful, high-value information that scans easily from the driver's seat; no decoration or minor details. [carplay]
- Make primary content large and clearly actionable. In general, the most important content and controls go in the upper half of the screen. [carplay]
- Elements that do similar things look similar throughout. [carplay]

Screens to expect. The system scales the interface so that it looks about the same size on each.

| Size | Shape | Source |
|---|---|---|
| 800x480 px | 5:3 | [carplay] |
| 960x540 px | 16:9 | [carplay] |
| 1280x720 px | 16:9 | [carplay] |
| 1920x720 px | 8:3 | [carplay] |

- Displays can be landscape or portrait. [carplay]

## Audio
- Let people start playback. In general avoid autoplay, unless the app has a single audio source or is resuming what was interrupted. [carplay]
- Avoid opening an audio session before you are ready to play: it silences the car's radio. [carplay]
- Start as soon as enough has loaded. Until then the system keeps the choice highlighted with a spinner. [carplay]
- Show the Now Playing screen when the audio is ready; don't hold playback back for titles or artwork, add them later. [carplay]
- After a temporary interruption such as a call, resume if audio was playing. After a permanent one, such as music started through Siri, don't. [carplay]
- Adjust relative levels in your own mix if needed, never the overall volume. [carplay]
- General: use audio controls only for their usual meaning, and don't respond to ones the app doesn't support. [playing-audio]

## Colour
- In general, prefer a limited palette that goes with the app's logo. [carplay]
- Avoid one colour for both interactive and noninteractive elements. [carplay]
- Support light and dark: CarPlay may switch by itself with the ambient light. [carplay]
- Test in a real car, by day and at night: brightness can bother a driver after dark, and low contrast washes out in sun. [carplay]

## Icons and images
CarPlay app icon

| Scale | Pixels | Source |
|---|---|---|
| @2x | 120x120 | [carplay] |
| @3x | 180x180 | [carplay] |

- Supply all artwork at @2x and @3x; the system picks and scales. [carplay]
- Mirror the iPhone app icon; no second design is needed. [carplay]
- Don't use a black icon background: lighten it or add a border, or it melts into the display. [carplay]

## Widgets in CarPlay
- CarPlay shows the small system family widget only, from the iPhone. [widgets]
- It is full-colour with the background removed, scaled up to fit the grid of the Widgets screen. [widgets]
- A widget that supports StandBy also works well in CarPlay. For StandBy, mark the background as removable. [widgets]
- Glanceable information and large text matter most here. [widgets]
- For StandBy, limit rich images and colour as carriers of meaning; scale up and rearrange the text. [widgets]
- Reviewer note: the StandBy advice is about distance, but the same widget reaches the car, so check it with the background off.
- General: text generally 11 pt or larger; a widget isn't real-time, so say when the data was updated if it matters. [widgets]

## Live Activities in CarPlay
- They appear on CarPlay Dashboard, by default as the compact leading and trailing views joined in one layout. [live-activities]
- Consider a custom layout for larger text or more information: declare support for ActivityFamily.small. [live-activities]
- The custom layout is shared with Apple Watch: design for both. [live-activities]
- Buttons and toggles are switched off in CarPlay. If people may be driving, prefer timely content to controls. [live-activities]
- When an activity ends, it leaves CarPlay at once, unlike the Lock Screen. [live-activities]
- General: medium weight text or heavier, key information legible at a glance, no ads, nothing sensitive. [live-activities]

| To verify a design | Values in pt | Source |
|---|---|---|
| Live Activity sizes | 240x78, 240x100, 170x78 | [live-activities] |
| Simulator, Widescreen | 1920x720 | [live-activities] |
| Simulator, Portrait | 900x1200 | [live-activities] |
| Simulator, Standard | 800x480 | [live-activities] |

- Test in the CarPlay simulator with Smart Display Zoom, under Settings > Display. The system may scale the activity to the car's screen. [live-activities]

## Not on the pages
Don't cite the HIG for any of these.
- Reviewer note: the list of accepted app types, entitlements, the names and limits of templates (rows, tabs, depth), and what is locked while the car moves.
- Reviewer note: text sizes, tap target sizes, margins and contrast figures for CarPlay. The platform tables in typography and accessibility have no CarPlay row.
- Reviewer note: sizes for list images, artwork or map elements; only the app icon has a size.
- Reviewer note: Siri, notifications, maps, app icons and SF Symbols in CarPlay. Those pages don't mention it.

## Where the pages disagree
- Reviewer note: carplay says there is no layout to adapt, then gives layout and colour rules. Apply those to the content you put into a template, and to artwork.
- Reviewer note: carplay lists its screen sizes in pixels and landscape only; live-activities gives some of the same sizes in points and adds a portrait one. Test portrait as well, and don't convert between the two.
- Reviewer note: live-activities says to prefer content over buttons in its CarPlay part, but not to include them at all in its watchOS part, for the same layout. Take the stricter reading when people are likely to be driving.
- Reviewer note: carplay says to mirror the iPhone icon and also to avoid a black background. An iPhone icon with a black background fails in the car, so lighten it or add the border there.
