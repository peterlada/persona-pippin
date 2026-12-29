# HIG foundations: reviewer's rules

Read from the live pages on 29 December 2026.

(must) = the page itself says must, never or required. "Avoid", "prefer", "consider", "aim", "don't" = the page's own plain advice, kept at that strength; unmarked = stated as ordinary guidance. (new, date) = the page's change log ties the rule to that revision. Paths are under developer.apple.com/design/human-interface-guidelines/. Rules are for all platforms unless one is named. "Reviewer note" = our reading, not Apple's.

## Design principles (reintroduced, Jun 2026)
- Eight principles: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight. They are tools for weighing priorities, with no single right way to apply them. [design-principles]
- Reviewer note: cite a principle only to explain why a finding matters; rest the finding itself on a specific rule below.
- Agency: take people straight to the task or content. Don't lock them into flows or modes; a guided flow is easy to skip or leave. Make mistakes easy to undo, without lost time or work. [design-principles]
- Familiarity: once an element has a look or behaviour, use it the same way everywhere. Show when controls are available and when content changes; use system patterns for alerts and choices. [design-principles]
- Flexibility: keep content and controls in predictable positions as the layout adapts, and ease the change with natural animation. [design-principles]
- Delight is not decoration: don't let it get in the way of the task. [design-principles]

## Designing for iPhone
- Limit the number of onscreen controls so the main task stands out; keep secondary details and actions a small step away. [designing-for-ios]
- Adapt to orientation, Dark Mode and Dynamic Type. [designing-for-ios]
- Controls in the middle or bottom of the display are easier to reach, so swiping back and swiping list rows matter especially. [designing-for-ios]

## Designing for iPad
- Use the large display to raise the content: minimise modal interfaces and full-screen transitions; place controls within reach but out of the way. [designing-for-ipados]
- Support touch, keyboard, trackpad and Apple Pencil; adapt to multitasking modes, and move smoothly to running in macOS. [designing-for-ipados]

## Designing for Mac
- Show more content with fewer nested levels and less modality than on small screens, at a density that doesn't strain the eyes. [designing-for-macos]
- Let people resize, hide, show and move windows; support full-screen mode. [designing-for-macos]
- Offer all of the app's commands in the menu bar, and handle keyboard shortcuts, including keyboard-only work. [designing-for-macos]
- Let people customise toolbars, the views in a window, colours and fonts. [designing-for-macos]
- Some Macs have a touch display: support standard touch gestures, with bigger targets and controls that grow when touched, but keep control size and density tuned for keyboard and pointer. Touch there is brief, not sustained. (new, Oct 2026) [designing-for-macos]

## iPhone Duo (whole page new, Sep 2026)
Two displays and a hinge. Everything in "Designing for iPhone" still applies.

### Layout
- Don't design a layout per pose. Two layouts cover the basics: compact width outside, regular width inside. [designing-for-iphone-duo]
- Build layouts from size classes, margins and safe areas; avoid fixed widths and anything tied to one display. [designing-for-iphone-duo]
- Keep functions and element state the same on both displays and in every pose. The inner display may show one more level of hierarchy, such as list plus detail. [designing-for-iphone-duo]
- Expand the existing layout on resize rather than reinventing it. While folding, move only what must stay visible and tappable; avoid extreme changes. [designing-for-iphone-duo]
- Keep content clear of three reserved regions: the outer camera (always there, grows into the Dynamic Island), the inner camera (only while active) and the fold (only when partly open). [designing-for-iphone-duo]
- Alerts, context menus, sheets and split views move for the fold by themselves; custom components use `ReservedRegion`. Prefer an even number of grid columns. [designing-for-iphone-duo]
- Consider `ArrangementView` where a layout is already two views: side by side or stacked = split, layered = overlay. Keep navigation containers (split views, tab views) outside it. [designing-for-iphone-duo]

### Bars on the side
- Toolbars, tab bars and navigation controls sit on the side of the outer display, and of the inner display in landscape. The inner display in portrait keeps horizontal bars. [designing-for-iphone-duo]
- In general, don't override that placement. Controls at the side don't switch sides for right-to-left languages. [designing-for-iphone-duo]
- Content space is asymmetrical: use safe areas, and allow for controls on the opposite edge when two apps share the inner display (each app's controls sit on its outer edge). [designing-for-iphone-duo]
- Order from the top: Back or Close, then prominent actions such as Done, then the remaining items in their original groups. Keep relative positions similar across poses. [designing-for-iphone-duo]
- Items overflow from the bottom up. Set visibility priorities so frequent actions and items carrying status, such as badges, stay longest. [designing-for-iphone-duo]
- Give each toolbar item that isn't text-only both a title and a symbol; the title appears in overflow menus. Keep text buttons to a minimum: they stay in a horizontal bar. [designing-for-iphone-duo]
- Group items with `ToolbarItemGroup`; avoid adding fixed spacing by hand. [designing-for-iphone-duo]
- Put your own overflow actions in the system overflow menu, and reserve the ellipsis symbol for overflow. [designing-for-iphone-duo]
- When space is short: navigation-focused views keep the tab bar and overflow the toolbar (the default); task-focused views minimise the tab bar and keep the toolbar. [designing-for-iphone-duo]
- Keep controls next to the content they affect: controls for a leading list stay above that list. [designing-for-iphone-duo]
- Consider the full display width for immersive views that don't scroll, if nothing meets the Dynamic Island or status bar. A background or header may span the width while scrolling content stays inset. [designing-for-iphone-duo]

## Layout and adaptability (revised, Sep 2026)
- What matters most goes near the top, on the leading side. [layout]
- Align related elements; indentation reads as subordination. Group with space, container shapes or separators. [layout]
- Use progressive disclosure (disclosure triangles, menus, nested views, scrolling sections) when there is too much to show at once. [layout]
- Set controls apart from content with Liquid Glass. Under controls, use a scroll edge effect instead of a solid or semi-opaque background. [layout]
- Extend full-screen backgrounds beneath sidebars, toolbars and tab bars. If a sidebar would hide something important in the image, a background extension effect helps. [layout]
- Decide layout by size class, not by device type or orientation, and consider every combination of compact and regular. [layout]
- Keep functions the same as size classes change; how much is visible may change, for example a tab bar becoming a sidebar or overflow items appearing. [layout]
- Respect safe areas, margins and layout guides, so the Dynamic Island, bars and other system UI don't cover content or controls. The page calls this essential. [layout]
- At larger text sizes, side-by-side views may need to stack, and rows and containers to grow, so that text isn't cropped or overlapping. [layout]
- Preview on several devices, size classes, localizations and text sizes, starting with the largest and smallest layouts. [layout]
- Scale background artwork to fill; don't change its aspect ratio. [layout]
- macOS: no controls and nothing critical along a window's bottom edge; avoid content behind the camera housing. [layout]
- watchOS: keep rows short: at most three glyph buttons or two text buttons in a row. [layout]
- Reviewer note: the layout page no longer lists device dimensions or margin values. Don't cite a fixed iPhone margin such as 16 pt as a HIG rule.

## Liquid Glass and materials
### Where glass belongs
- Two layers: Liquid Glass is the functional layer for controls and navigation (tab bars, sidebars), floating over the content layer. [materials]
- Liquid Glass doesn't belong in the content layer. Use standard materials there, including for app backgrounds. [materials]
- The one exception: content-layer controls with a transient interactive part, such as sliders and toggles, take on glass while someone is operating them. [materials]
- Reviewer note: a glass card, list row, content tile or full-screen background is a finding. Glass on a tab bar, sidebar or toolbar button is not.
- Standard components get glass automatically. On custom controls use it sparingly, only for the most important functional elements. [materials]

### Regular or clear
- Regular blurs and adjusts the brightness of what is behind it; most system components use it. Use it when the background could hurt legibility or the component holds a lot of text (alerts, sidebars, popovers). [materials]
- Use clear only for components over visually rich backgrounds, such as photos and video. [materials]
- Clear glass over bright content: consider a dark dimming layer of 35% opacity. None is needed over dark enough content or with AVKit's standard playback controls. [materials]
- Glass changes with the person's preferred look, reduced transparency and increased contrast. [materials] Reviewer note: check custom glass with those settings on.

### Colour on glass
- Glass has no colour of its own; it picks up what is behind it. Symbols and text on toolbars and tab bars are monochrome by default, darker over light content and lighter over dark. [color]
- Apply colour to glass, and to symbols and text on it, sparingly: for status or a primary action. [color]
- To stress a primary action, colour the background, not the symbol or label, as the system does for Done. Refrain from colouring the backgrounds of several controls. [color]
- Over colourful content, prefer monochrome toolbars and tab bars, or an accent colour that clearly differs. In a mostly monochrome app, the brand colour can work well as the accent. [color]
- Colourful content may pass under controls while scrolling, but the resting state, such as the top of a scroll view, stays clearly legible. [color]

### Standard materials (content layer)
- iOS, iPadOS: four remain: ultra-thin, thin, regular (default), thick. Thicker gives text and fine detail better contrast; thinner keeps more context. [materials]
- Choose a material by its purpose, not by the colour it seems to give; system settings change its look. [materials]
- Put vibrant system colours on top of any material; plain greys such as systemGray3 can become hard to see. [materials]
- iOS, iPadOS: in general avoid quaternary labels on thin and ultra-thin; the contrast is too low. [materials]
- watchOS: avoid removing or replacing the default material behind a modal sheet. [materials]

## Colour
- Avoid giving one colour two meanings; for example, text in the brand colour that isn't tappable where that colour marks buttons. [color]
- Prefer system colours. A custom colour needs light and dark variants, each with an increased-contrast option that is markedly more distinct. [color]
- Even an app with a single appearance supplies both light and dark colours, so Liquid Glass can adapt. [color]
- Avoid hard-coding system colour values: they may change between releases. Use the `Color` API. [color]
- Avoid redefining semantic colours, such as separator used for text or secondary label used as a background. [color]
- Avoid relying on colour alone to tell things apart, show interactivity or carry essential information; add text or a shape. [color]
- Red-green and blue-orange are hard pairs for colour-blind people. [accessibility]
- iOS, iPadOS: grouped background colours go with grouped tables, the system set with everything else. In both: primary for the view, secondary for groups in it, tertiary for groups inside those. [color]
- Embed a colour profile in every image; sRGB is accurate on most displays. For wide colour, use Display P3 at 16 bits per channel, exported as PNG. [color]
- macOS: a person's own accent colour replaces the app's, except on sidebar icons given a fixed colour. [color]

## Dark Mode
- Avoid an app-specific appearance setting; people expect the system choice to be followed. [dark-mode]
- Both appearances need to look good, and Auto can switch while the app is running. [dark-mode]
- A dark-only interface is for rare cases, such as immersive media viewing. [dark-mode]
- Contrast of 4.5:1 is the floor; with custom colours aim for 7:1, especially in small text. [dark-mode]
- Test Dark Mode with Increase Contrast on, with Reduce Transparency on, and with both. Increase Contrast can make dark text on a dark background worse. [dark-mode]
- Dark colours aren't simple inversions. Use semantic colours or a Color Set with both variants; avoid hard-coded values. [dark-mode]
- iOS, iPadOS: prefer system backgrounds. They change from base to elevated in sheets, popovers and multitasking; a custom background can hide that separation. [dark-mode]
- Slightly darken images with white backgrounds so they don't glow. [dark-mode]
- Use one image if it works in both appearances; otherwise adjust it or supply two. An icon may need an outline in one of them. [dark-mode]
- Use system label colours for labels and system views for text fields and text views. [dark-mode]
- watchOS doesn't support Dark Mode. [dark-mode]

## Typography
### Sizes
- Default and minimum text sizes, for system and custom fonts: iOS and iPadOS 17 pt and 11 pt; macOS 13 pt and 10 pt; watchOS 16 pt and 12 pt. [typography] [accessibility]
- iOS, iPadOS text styles at Large, the default setting [typography]:

| Style | Weight | Size / leading (pt) | Emphasized |
|---|---|---|---|
| Large Title | Regular | 34 / 41 | Bold |
| Title 1 | Regular | 28 / 34 | Bold |
| Title 2 | Regular | 22 / 28 | Bold |
| Title 3 | Regular | 20 / 25 | Semibold |
| Headline | Semibold | 17 / 22 | Semibold |
| Body | Regular | 17 / 22 | Semibold |
| Callout | Regular | 16 / 21 | Semibold |
| Subhead | Regular | 15 / 20 | Semibold |
| Footnote | Regular | 13 / 18 | Semibold |
| Caption 1 | Regular | 12 / 16 | Semibold |
| Caption 2 | Regular | 11 / 13 | Semibold |

- iOS, iPadOS Body runs from 14 pt (xSmall) to 23 pt (xxxLarge), then through the accessibility sizes: AX1 28, AX2 33, AX3 40, AX4 47, AX5 53 pt (62 pt leading). [typography]
- Emphasized weights are listed for every style (new, Dec 2025); get them with `bold()`. On iOS, Large Title and Titles 1 and 2 go to Bold, Title 3 and smaller to Semibold. [typography]
- macOS built-in styles: Large Title 26, Title 1 22, Title 2 17, Title 3 15, Headline 13 bold, Body 13, Callout 12, Subheadline 11, Footnote and Captions 10 pt. macOS doesn't support Dynamic Type. [typography]

### Style
- Consider the built-in text styles: they bring hierarchy, Dynamic Type and the accessibility sizes. [typography]
- In general avoid Ultralight, Thin and Light; prefer Regular, Medium, Semibold or Bold. A thin custom font needs to be larger than the sizes above. [typography]
- Minimise the number of typefaces, even in a highly customised interface. [typography]
- Show hierarchy through weight, size and colour, and keep it when text size changes. [typography]
- Avoid tight leading for three or more lines; looser leading helps wide columns and long passages. [typography]
- A custom font supports Dynamic Type and Bold Text as system fonts do, and stays legible at every size. [typography] It can work well for headlines, with system fonts for body and captions. [branding]
- Don't embed system fonts; use `Font.Design` (`.default`, `.serif` for New York). [typography]

### Dynamic Type
- Check the layout, text and glyphs at all sizes, with Larger Accessibility Text Sizes turned on. [typography]
- The largest accessibility size should lose no useful text compared with the largest standard one. [typography]
- Avoid truncating text in scrolling areas unless a separate view shows it all; let labels wrap. [typography]
- Meaningful icons grow with the text; SF Symbols do so by themselves. [typography]
- At large sizes, consider stacking text above glyphs and timestamps, and using fewer columns. [typography]
- Not everything has to grow: content comes first, and people don't expect tab titles to scale with it. [typography]

## Accessibility
### Vision
- Ideally text can be enlarged by at least 200% (140% on watchOS), through Dynamic Type or the app's own control. [accessibility]
- Contrast (WCAG AA, as Accessibility Inspector applies it): 4.5:1 for text up to 17 pt; 3:1 at 18 pt; 3:1 for bold text of any size. [accessibility]
- If the default colours miss that, at least meet it when Increase Contrast is on. Check light and dark. [accessibility]
- Reviewer note: [dark-mode] gives a floor of 4.5:1 with no exception for size or weight. Below 3:1 is a clear failure; between 3:1 and 4.5:1 on large or bold text, name both pages.

### Targets and gestures
- Control size, default and minimum: iOS and iPadOS 44x44 pt and 28x28 pt; macOS 28x28 pt and 20x20 pt; watchOS 44x44 pt and 28x28 pt. [accessibility]
- Reviewer note: 44 pt is the default to aim for, 28 pt the floor. Between the two is a weakness, not a violation of this page.
- Spacing matters as much as size: about 12 pt of padding around elements with a bezel, about 24 pt around the visible edges of those without. [accessibility]
- Use the simplest gesture for frequent actions; avoid custom multifinger and multihand gestures. [accessibility]
- Core functions work through more than one kind of interaction: a swipe to dismiss or delete also has a button. [accessibility]
- Label elements so Voice Control, Switch Control, AssistiveTouch and Full Keyboard Access work, and test with them. Avoid overriding system keyboard shortcuts. [accessibility]

### Hearing, time and motion
- Don't give crucial information by audio alone: offer captions, subtitles or transcripts to suit the media. [accessibility]
- Consider pairing sound cues with matching haptics, and add visual cues. [accessibility]
- Minimise elements that dismiss themselves on a timer; prefer an explicit action. [accessibility]
- Avoid autoplaying audio or video without easy-to-find start and stop controls; consider a global setting to turn autoplay off. [accessibility]
- With Reduce Motion on, cut automatic and repeated animation, including zooming, scaling and peripheral motion. [accessibility]
- To reduce motion: tighten springs, track the finger directly, replace x, y and z transitions with fades, avoid animating depth or blur. [accessibility]
- Video playback responds to Dim Flashing Lights. [accessibility]
- Assistive Access (iOS, iPadOS): keep to core functions, one interaction per screen, and ask twice before anything hard to undo. [accessibility]

## VoiceOver
- Label all key elements. System controls come with generic labels: give them more descriptive ones, and keep labels current as the interface changes. [voiceover]
- Describe meaningful images, and only what the image itself adds; captions are read anyway. Hide purely decorative ones. [voiceover]
- Give each chart or infographic a short description of what it conveys, and make its interactions available too. [voiceover]
- Give every screen a unique, succinct title, and use accurate section headings. [voiceover]
- Where a relationship is only visual, express it: group an image with its caption so they are read together, and check the reading order. [voiceover]
- Announce visible content and layout changes with `AccessibilityNotification`. [voiceover]
- Support the rotor where possible (headings, links and other content types). [voiceover]

## Motion
- Add motion for a purpose, not for its own sake; excess distracts and can cause discomfort. [motion]
- Motion is optional: avoid making it the only carrier of important information; add haptics or audio. [motion]
- Feedback animation is brief and precise, and follows the gesture: a view that slid down from the top doesn't leave sideways. [motion]
- In general avoid adding motion to frequent interactions; standard elements already have subtle animation. [motion]
- Let people act without waiting for an animation to finish, especially one they see often. [motion]

## Icons and SF Symbols
### Interface icons
- Simple, familiar metaphors tied directly to the action or content. [icons]
- All icons share size, level of detail, stroke weight and perspective; in general their weight matches adjacent text. [icons]
- Don't draw a selected version for toolbars, tab bars or buttons: the system does it. [icons]
- Include text in an icon only when it is essential, and localize it. [icons]
- Custom icons are vector (PDF or SVG) and have an accessibility label. [icons]
- Avoid replicas of Apple hardware; if you must show it, use Apple Design Resources images or SF Symbols. [icons]
- Standard symbols: Done or Save `checkmark`; Cancel or Close `xmark`; Delete `trash`; Add `plus`; More `ellipsis`; Share or Export `square.and.arrow.up`; Search `magnifyingglass`; Filter `line.3.horizontal.decrease`; Compose `square.and.pencil`; Rename `pencil`; Copy `document.on.document`; Undo `arrow.uturn.backward`; Account `person.crop.circle`; Select `checkmark.circle`. [icons]
- Reviewer note: flag one of these symbols used for another meaning. The page offers the list as symbols you can use, so a different symbol for one of these actions is a suggestion, not a violation.

### SF Symbols
- Symbols, or images confusingly like them, are prohibited in app icons, logos and trademarks. [sf-symbols]
- Outline suits toolbars, lists and places beside text; fill suits iOS tab bars, swipe actions and selection. The view often picks the variant itself. [sf-symbols]
- Check the rendering mode (monochrome, hierarchical, palette, multicolor) at each size and background. [sf-symbols]
- Variable color shows change, such as level or progress; don't use it for depth, which is hierarchical's job. [sf-symbols]
- Animate symbols judiciously, each for a clear purpose. Bounce: something happened or needs doing. Pulse, breathe, variable color: ongoing activity. Wiggle: an overlooked change or call to action. Replace: a change of state. [sf-symbols]
- Base custom symbols on the template of a similar one, label them for VoiceOver, and avoid drawing your own badges and enclosures (use the component library). [sf-symbols]
- Symbols showing Apple products or features can't be customised, and some carry usage limits. [sf-symbols]

## App icons
- iOS, iPadOS, macOS: square layers, 1024x1024 px; the system rounds the corners. watchOS: 1088x1088 px, masked to a circle. Provide unmasked layers: pre-masking spoils highlights and leaves jagged edges. [app-icons]
- Provide an Icon Composer file for the most control. A flat bitmap also works: the system splits it into two layers and applies glass only to large, simple shapes, not to text or thin lines. (new, Oct 2026) [app-icons]
- iOS, iPadOS, macOS have six appearances: default and dark, plus clear and tinted, each in light and dark. The system generates those you don't provide. [app-icons]
- Keep the core features the same in every appearance; avoid swapping elements in and out. Base the dark icon on the light one, without excessively bright images. [app-icons]
- One simple idea, few shapes, centred, on a solid or gradient background. Consider filled, overlapping shapes. [app-icons]
- Foreground layers: clear edges, not soft or feathered; varied opacity for depth; prefer vectors, with text outlined. An imported background is full-bleed and opaque. [app-icons]
- Leave highlights, shadows, bevels, blurs and glows to the system. [app-icons]
- Text only when essential to the experience or brand; avoid words such as "Watch", "Play" or "New". [app-icons]
- Prefer illustration to photos; avoid very thin lines, sharp corners, UI components and screenshots. No Apple hardware. [app-icons]
- Keep the design consistent across platforms. watchOS: avoid a black background. [app-icons]
- iOS, iPadOS: each alternate icon needs its own set of variants: dark, clear, tinted (required). Avoid one that could be mistaken for another app. [app-icons]

## Images
- Bitmaps: @2x and @3x for iOS; @2x for iPadOS and watchOS; @1x and @2x for macOS. [images]
- PNG (de-interlaced) for bitmap art, JPEG or HEIC for photos, PDF or SVG for flat art and icons. [images]

## Branding
- Use the accent colour judiciously: minimise it on controls and keep it for primary actions and status, such as unread badges or the selected tab's icon. To show more brand colour, consider the content layer, scrolling beneath the glass. (new, Sep 2026) [branding]
- Branding defers to content: an element that only shows a brand asset takes space from it. Aim for unobtrusive branding. [branding]
- Resist repeating the logo in the app unless it gives needed context. [branding]
- Avoid using the launch screen for branding; a welcome or onboarding screen can carry it. [branding]
- Apple trademarks (must) not appear in the app's name or images. [branding]

## Privacy and permissions
- Ask only for data a feature needs, as specifically as possible, and ideally when someone uses that feature. [privacy]
- Avoid asking at launch unless the app can't work without it. [privacy]
- Purpose string: one brief, specific, complete sentence saying how the data is used; sentence case, active voice, final period. "Needed for a better experience" fails. [privacy]
- A custom screen before a system permission alert has one button, titled like "Continue" or "Next", not "Allow". No Cancel, Close or other action, unless needed for a legal consent. [privacy]
- Tracking: never put a misleading screen before the system alert; incentives, imitation requests, pictures of the alert and arrows to "Allow" cause rejection. (must) [privacy]
- Tracking at launch: show the system alert before collecting any tracking data. (must) [privacy]
- Consider the location button for one-time location; its text fits without truncation at all accessibility sizes and in every language. [privacy]
- Prefer passkeys, Password AutoFill or Sign in with Apple; avoid relying only on passwords, and avoid custom authentication schemes. [privacy]
- Keep secrets in the keychain, never in plain-text files. (must) [privacy]
- App Store privacy details are required with each submission. (must) [privacy]
- macOS: sandboxing is required for the Mac App Store. (must) [privacy]

## Writing
- Choose a voice and a list of common terms, and vary the tone with the situation. [writing]
- Put the most important information first; split separate ideas across screens; cut every word that isn't needed. [writing]
- Buttons and links almost always start with a verb; clear beats clever ("Send", not "Let's do it!"). Avoid "Click here". [writing]
- Title case or sentence case is your choice: pick one per type of element and keep to it. [writing]
- Multi-step flows: a start label such as "Get Started", then either "Continue" or "Next" throughout, then "Done". [writing]
- Use "my" and "your" sparingly ("Favorites", not "Your Favorites") and don't switch between them. Avoid "we" altogether, above all in errors: "Unable to load content". (new, Dec 2025) [writing]
- Name the gesture for the device: "tap" on iPhone and iPad, not "click". [writing]
- Empty states say what to do next, with a button or link if possible; no crucial information there, since it will vanish. [writing]
- Errors sit next to the problem, don't blame, and say how to fix it ("Use 8 characters or more"). Skip "oops" and "uh-oh". [writing]
- Settings labels are practical. If one needs an explanation, describe the on state only. Link straight to a setting instead of describing where it is. [writing]
- Label every text field, and give a hint such as "name@example.com". [writing]

## Inclusion
- Address people as "you", not "the user"; consider keeping "we" and "our" for the company. [inclusion]
- Avoid undefined technical terms; replace colloquial expressions; think hard before using humour. [inclusion]
- Avoid needless gender in copy, avatars and glyphs; if you must ask for gender, offer more than two answers, a way to describe oneself, and a way not to say. [inclusion]
- Show a range of people; avoid stereotyped jobs, families and wealth. Don't use a disability as a negative word. [inclusion]
- Follow the person's region for dates, times and money. [inclusion]

## Right to left
- Prefer system components and standard layouts: they flip by themselves. [right-to-left]
- Align one- and two-line text with the interface direction, but a paragraph (three or more lines) with its own language. All items in a list share one alignment. [right-to-left]
- Don't reverse the digits within a number. Do reverse a sequence of numerals that shows progress or order, but never flip the numerals themselves (must). [right-to-left]
- Flip sliders, progress indicators, and back, next and previous buttons; back (must) point right. [right-to-left]
- A control that means an actual direction (must) keep it. [right-to-left]
- Flip icons that show text, reading direction or forward motion. Don't flip logos, checkmarks, photos or, in general, real-world objects such as clocks. [right-to-left]
- Reverse the positions of images shown in a meaningful order, not the images themselves. [right-to-left]

## Where the pages disagree
- "We": [writing] says avoid it altogether; [inclusion] allows it for the company. Reviewer note: flag it in errors and status text; elsewhere treat it as a style point.
- Contrast: [accessibility] allows 3:1 for large or bold text; [dark-mode] states 4.5:1 as the minimum without exceptions.
- watchOS text: the minimum is 12 pt, yet the same page's Footnote styles fall to 11 and 10 pt at the smallest settings. [typography] Reviewer note: don't flag a system text style for this.
