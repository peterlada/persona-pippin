# HIG patterns, inputs and system experiences: reviewer's rules

Read from the live pages on 29 December 2026.

(must)/(never)/(required) = the page itself uses that word. "Needs to" is kept where the page says it. "Avoid", "prefer" and "consider" are the page's own softer strengths; an unmarked imperative is plain guidance, not law. Page names in brackets are paths under developer.apple.com/design/human-interface-guidelines/. "(new, Mon YYYY)" = the page's latest change covers this point. "Reviewer note:" = our reading, not Apple's. watchOS-only sections are in the watch file.

## Launching
- Be usable at once; some people won't wait more than a couple of seconds. [launching]
- iOS and iPadOS: provide a launch screen (required); the system swaps it for the first screen quickly. macOS and watchOS don't require one. [launching]
- Make the launch screen almost identical to the first screen, matching orientation and light or dark appearance, so nothing flashes at the swap. If a plain colour comes first, show only that colour. [launching]
- Avoid text on the launch screen: it can't be localised. [launching]
- No advertising, logo or branding on it either, unless a fixed part of the first screen. [launching]
- A splash screen is separate: if needed, consider it at the start of onboarding, shown only long enough to read at a glance. [launching] [onboarding]
- Restore the previous state on restart in as much detail as possible, down to scroll position. [launching]

## Loading
- Show something straight away: consider placeholder text, graphics or animation, replaced as content arrives. A blank wait reads as a fault. [loading]
- Load in the background so people can do other things; for a long wait, give them something interesting to look at. [loading]
- Anything longer than a moment or two gets a progress indicator: determinate when the duration is known, indeterminate when it isn't. [loading]
- Consider Background Assets for large files, and enough bundled content that nobody waits before starting. [loading] [onboarding]

## Onboarding
- Onboarding comes after launch and is only for when the app can't explain itself; keep it fast, fun and optional. [onboarding]
- Teach by doing: let people safely try the real action instead of reading about it. [onboarding]
- Consider tips in context (TipKit) instead of one up-front flow, each placed near the thing it describes. [onboarding]
- A flow people have to go through is brief and asks them to memorise little. Teach the app, not the system. [onboarding]
- Consider making a separate tutorial optional; once skipped, don't show it again at later launches, but keep it easy to find in help, account or settings. [onboarding]
- Avoid licence details in the flow; the App Store can show agreements. [onboarding]
- Postpone setup and customisation that isn't essential; ship sensible defaults. [onboarding]
- Consider asking for a permission in onboarding only if the app can't work without it; otherwise ask when the feature that needs it is first used. [onboarding]
- Prefer letting people use the app before asking for a rating or a purchase. [onboarding]
- Reviewer note: the purchase page also says to show subscription benefits at first launch (see In-app purchase). Read together: explain the value early, but leave a clear free way in.

## Offering help and tips
- Match help to the task: an inline view for one or two steps, a tutorial for complex work. Tie it to what the person is doing now and make it easy to dismiss. [offering-help]
- Avoid explaining how standard components work, and use the platform's words: "tap" on iPhone, "click" on Mac. [offering-help]
- A feature needing more than three actions is probably too complicated for a tip. [offering-help]
- Tips are one or two sentences, direct and about the action. Avoid promotion or unrelated features. [offering-help]
- Set eligibility rules so people who already use the feature don't see its tip, and space tips out, for example one every 24 hours. [offering-help]
- macOS tooltips: 60 to 75 characters at most where possible, sentence case; avoid repeating the control's name. [offering-help]

## Settings
- Choose defaults that suit the most people, so many never need to open settings. [settings]
- Minimise the number of settings, and avoid asking for what you can detect, such as Dark Mode. [settings]
- Respect systemwide settings and avoid your own duplicate of them (accessibility, scrolling, authentication): a copy suggests the system's choice doesn't apply. [settings]
- The in-app settings area is for general options people rarely change. [settings]
- Prefer putting task options (show or hide, reorder, filter) on the screen they affect, not in settings. [settings]
- Only the most rarely changed options go in the system Settings app; if you use it, consider a button that opens it from your app. [settings]
- macOS: Settings lives in the App menu and opens with Command-Comma; avoid a button for it in a window's toolbar. [settings]

## Accounts and sign-in
- Require an account only if the core function needs one; otherwise let people use the app without it. [managing-accounts]
- Put sign-in off for as long as you can; people abandon apps that ask before giving anything useful. [managing-accounts] [sign-in-with-apple]
- If an account is required, the sign-in view says why, what it brings and how to sign up, briefly and warmly. [managing-accounts]
- Without Sign in with Apple, prefer a passkey (iOS, iPadOS, macOS). If you keep passwords, add two-factor authentication. [managing-accounts]
- A required account comes first: explain why, let people set it up, then offer Sign in with Apple and other methods. [sign-in-with-apple]
- Name the method on the button ("Sign In with Face ID", not "Sign In"), and only methods this device has. [managing-accounts]
- In general, avoid an in-app switch for Face ID or Touch ID: that choice is made at system level. [managing-accounts]
- Avoid the word "passcode" for app authentication; it means the device's code. [managing-accounts]
- Show how someone is signed in, for example "Using Sign in with Apple", in settings or account. [sign-in-with-apple]

### Deleting an account
- An app that lets people create an account (must) also let them delete it; deactivation isn't enough. [managing-accounts]
- Offer deletion in the app, or (must) link directly to the web page that does it; make the link easy to find, not buried in the privacy policy or terms. [managing-accounts]
- Say when deletion will complete, and tell people when it has. Consider a scheduled date too, but always with an immediate option. [managing-accounts]
- With in-app purchases, explain that Apple keeps billing until the subscription is cancelled, whatever happens to the account, and how to cancel or ask for a refund. [managing-accounts]
- Deletion has to be supported even if the subscription wasn't bought in the app. If the account came from Sign in with Apple, revoke its tokens. [managing-accounts]

### Sign in with Apple
- The button is at least as large as the other sign-in buttons and visible without scrolling. [sign-in-with-apple]
- Only three titles exist, all ending "with Apple": Sign in, Sign up or Continue. Use one variant consistently. [sign-in-with-apple]
- Minimum 140 pt wide and 30 pt high, with a margin of 1/10 of the button's height. 44 pt is the default and recommended height in iOS. [sign-in-with-apple]
- White button on dark backgrounds, black on light, outlined white on light ones where plain white lacks contrast; avoid the outline on dark or saturated colours. [sign-in-with-apple]
- Custom button: logo and title both black or both white on a black or white background, corner radius like the app's other buttons, Apple's logo file uncropped at the button's height. (Never) draw your own logo. App Review checks all custom ones. [sign-in-with-apple]
- Custom button with the system font: title size is 43% of the button height (19 pt in 44 pt, 24 pt in 56 pt); at least 8% of the width between title and right edge. [sign-in-with-apple]
- Don't ask these users for a password, and avoid asking for a personal email when they gave a relay address. If you identify people by email, you can show them the relay address in the app. [sign-in-with-apple]
- Say whether extra data is required or optional; declining optional data doesn't block the account or any feature. [sign-in-with-apple]
- Consider offering to link Sign in with Apple to an account someone already has. [sign-in-with-apple]

## Notifications: asking, urgency, marketing
- Consent comes before any notification. [managing-notifications] [notifications]
- Give each non-communication notification a truthful interruption level: Passive (read at leisure), Active (default), Time Sensitive (affects the person, needs attention now), Critical (health and safety, extremely rare). [managing-notifications]
- Passive and Active break through nothing. Time Sensitive passes scheduled delivery and Focus but not the Ring/Silent switch. Critical passes all three and (must) have an entitlement. [managing-notifications]
- Time Sensitive is only for something happening now or within an hour. [managing-notifications]
- (Never) send marketing as Time Sensitive. [managing-notifications]
- Promotional notifications need explicit permission first (must), asked in your own interface that says what you will send and makes both yes and no easy. [managing-notifications]
- With marketing or informational notifications you (must) also have an in-app settings screen where people can change that choice. [managing-notifications]
- Send one when an important task finishes in the background; avoid one for routine tasks. [multitasking]

## Notifications: content and behaviour
- Avoid more than one notification for the same thing, even if nobody responded. [notifications]
- Avoid telling people to do specific tasks in the app: they forget once it is dismissed. Offer an action button if the task is simple. [notifications]
- Avoid sensitive or personal details; others may see the screen. [notifications]
- Errors go in an alert, not a notification. [notifications]
- App in the foreground: the notification isn't shown, so surface the news quietly in the interface. [notifications]
- Title: short, title-style capitals, no end punctuation, and informative. If it would only be generic, let the system show the app name. [notifications]
- Body: full sentences, sentence case, proper punctuation; don't truncate it yourself. Avoid the app name or icon, which the system already shows. [notifications]
- Provide generic text for hidden previews ("Reminder", "New comment") in sentence-style capitals. [notifications]
- A custom sound is short, distinctive and professionally made; don't rely on it for important information. You can't add a vibration in code. [notifications]
- Up to four actions, each a short title-case label with a simple icon and no app name. Avoid an action that only opens the app; prefer non-destructive ones. [notifications]
- A badge shows only the number of unread notifications, not dates, scores, prices or any other number. Update it as soon as they are opened. [notifications]
- Don't let a badge be the only sign of something essential, and avoid drawing your own imitation badge: some people have turned badges off. [notifications]
- Reviewer note: a streak or a "cards due" count on the icon falls under the same badge rule unless it matches unread notifications.

## In-app purchase and subscriptions
Page renamed "Apple In-App Purchase" and refined (new, Sep 2026).
- Let people experience the app before buying; with auto-renewable subscriptions, consider limited free access (freemium, metered paywall or free trial). [apple-in-app-purchase]
- The store looks like the rest of the app, with plain product names that don't wrap or truncate. [apple-in-app-purchase]
- Show the total billing price of every purchase, whatever its type. [apple-in-app-purchase]
- When someone can't pay (parental restrictions, for example), consider hiding the store or explaining why it is unavailable. [apple-in-app-purchase]
- Use the system confirmation sheet; don't alter or copy it. [apple-in-app-purchase]

### The sign-up screen
- It needs to include: subscription name, duration and what each period provides; the billed amount localised for territory and currency; a way for subscribers to sign in or restore purchases. Links to the Terms of Service and Privacy Policy belong in the app and in the App Store metadata. [apple-in-app-purchase]
- In Apple's example the amount actually billed is the most prominent price, and a per-month breakdown of a longer plan is subordinate. [apple-in-app-purchase]
- Options have short names that tell them apart, each with price and duration; an introductory offer also shows how long it lasts and the standard price afterwards. [apple-in-app-purchase]
- A free trial says how long it is, that payment starts automatically when it ends, and how much. [apple-in-app-purchase]
- Ask only for necessary information at sign-up; leave the rest until afterwards. [apple-in-app-purchase]
- In onboarding, show what subscribing brings, call clearly for action and summarise the terms. [apple-in-app-purchase]
- Prompt at relevant moments, such as near a free limit, and only people who aren't already subscribed. If the subscription is also sold elsewhere, provide sign-in so nobody pays twice. [apple-in-app-purchase]
- Put a way to subscribe in the app's settings. [apple-in-app-purchase]

### Managing, cancelling, refunds, codes
- Summarise the subscription with its next renewal date; consider placing it in settings or account beside the manage option, and using the system's management view (showManageSubscriptions(in:)). [apple-in-app-purchase]
- Always make cancelling easy: a deep or hard-to-recognise manage option feels like obstruction. When someone cancels, consider a reminder of what they lose, another plan or a discount. [apple-in-app-purchase]
- Refund button: "Refund" or "Request a Refund", visible without scrolling or a further screen even when help comes first. Avoid commenting on Apple's refund policy. [apple-in-app-purchase]
- Offer codes: consider a "Redeem Code" button on the paywall, in onboarding or in settings. Custom codes can't be redeemed in App Store account settings, so say where they work. [apple-in-app-purchase]
- If Family Sharing is on (up to five more people), mention it prominently where the subscription is described. [apple-in-app-purchase]

## Ratings and reviews
- Ask only after real engagement, such as finishing a significant task. Avoid first launch and onboarding. [ratings-and-reviews]
- Avoid interrupting a task; look for a natural break. [ratings-and-reviews]
- Consider leaving one or two weeks at minimum between requests, and only after more engagement. [ratings-and-reviews]
- Prefer the system prompt (RequestReviewAction); it appears at most three times per app in 365 days. [ratings-and-reviews]

## Haptics
- Use system patterns only for their documented meaning; otherwise a generic or custom one. [playing-haptics]
- iPhone: notification haptics (success, warning, error) report an outcome; impact (light, medium, heavy, rigid, soft) goes with something visual landing or colliding; selection marks a value changing. [playing-haptics]
- One pattern, one meaning throughout the app: the pattern people learn for failure isn't reused for success. [playing-haptics]
- Prefer haptics that go with visual or audio feedback, matched to the animation's intensity and sharpness. [playing-haptics]
- Avoid overuse: a haptic that suits an occasional moment tires when frequent. In most apps prefer short haptics on discrete events. [playing-haptics]
- Make haptics optional: people can turn them off and lose nothing essential. [playing-haptics]
- Toggles, sliders and pickers already play haptics on supported iPhones. Reviewer note: watch for a custom one added on top. [playing-haptics]

## Audio
- In silent mode only audio people explicitly start should play; sound effects, clicks and soundtracks stay quiet. [playing-audio]
- Category by purpose: Ambient (not essential, mixes with other audio, obeys the silence switch), Solo ambient (the same but silences other audio), Playback (essential, ignores the switch, can run in the background). The page names a foreign-language teaching app as a Playback example. [playing-audio]
- Reviewer note: a language app therefore has two kinds of sound. Recordings someone plays fit Playback; effects such as a "correct" chime should still obey the switch.
- Don't stop another app's music unless you need to. After temporary audio, tell other apps they can resume (notifyOthersOnDeactivation). [playing-audio]
- Don't adjust the overall volume, only relative levels within the app. Use the system volume view and permit rerouting. [playing-audio]
- Connecting headphones reroutes without a gap; disconnecting them pauses playback at once. [playing-audio]
- After an interruption, resume by type: a call is resumable, a newly started playlist isn't. Shorter interruptions such as directions: lower or pause, then restore. [playing-audio] [multitasking]
- Respond to Control Center and headphone controls only when playing audio, in a clear audio context or connected over Bluetooth or AirPlay. Avoid giving a control a new meaning. [playing-audio]
- Avoid sound as the only carrier of important information, on every platform. [playing-audio]

## Feedback
- Match delivery to importance: status sits quietly near what it describes; possible data loss interrupts. [feedback]
- Give feedback in more than one form (colour, text, sound, haptics) so it reaches everyone. [feedback]
- Alerts are for critical, ideally actionable information; overuse weakens them. [feedback]
- Warn before data loss that is unexpected and irreversible; don't warn when losing the data is the point of the action. [feedback]
- Confirm success only for significant tasks; people assume the rest worked. [feedback]
- When a command can't be carried out, say so and why. [feedback]

## Modality
- Go modal only for a clear benefit; keep the task short and give it a title. [modality]
- Avoid an app within an app: if there must be subviews, one path through them, and no button that could be mistaken for the dismiss button. [modality]
- Always give an obvious way out: on iOS and iPadOS a button in the top toolbar or a swipe down. [modality]
- Before closing loses someone's content, by gesture or button, explain and offer a way to keep it, such as an action sheet with a save option. [modality]
- Let people dismiss one modal view before showing another. An alert may sit on top, but (never) two alerts at once. [modality]

## Undo
- Say what will be undone: "Undo Name", one or two words after the system's prefix in the shake alert. [undo-and-redo]
- Show the result, scrolling to it if it is off screen. [undo-and-redo]
- Avoid needless limits on the number of undos. [undo-and-redo]
- iOS, iPadOS: avoid redefining shake or the three-finger swipe. [undo-and-redo]
- Add undo and redo buttons only when necessary, with the standard symbols, in a toolbar. [undo-and-redo]

## Gestures
- More than one way to do everything: don't assume a person can make a given gesture. [gestures]
- Avoid giving tap or swipe an unusual meaning, and avoid inventing a gesture for a standard action. [gestures]
- Respond during the gesture, so people can predict the result and see how far to go. [gestures]
- Show when a gesture or button isn't available; otherwise the app seems frozen. [gestures]
- Custom gestures only when necessary: discoverable, easy, distinct, and not the only way to an important action. If it is hard to describe simply, it is hard to learn. [gestures]
- A shortcut gesture adds to the visible control: keep the Back button as well as the edge swipe. [gestures]
- Avoid conflicts with system gestures. iOS and iPadOS: three-finger swipe left undoes, right redoes; three-finger pinch in copies, out pastes; shake undoes or redoes. Four-finger swipe switches apps (iPadOS). [gestures]
- macOS with touch (new, Oct 2026): keep layout and control sizes the same, enlarge tap targets instead, and don't make touch the only route to a feature. [gestures]

## Full screen and multitasking
- Full screen keeps essential controls present or easy to reveal; toolbars may hide while content is the focus if a familiar tap or swipe brings them back. [going-full-screen]
- iOS: keep the normal Home indicator behaviour; consider requiring two swipes to exit only if accidental exits happen. [going-full-screen]
- Pause what needs attention when people switch away and continue as if they had never left; finish tasks they started in the background. [multitasking]
- iPadOS: apps aren't told which multitasking layout is in use, so the layout has to adapt to any window size. [multitasking]

## Entering data
- Don't ask for what the system already knows or can supply with permission. [entering-data]
- Offer choices (picker, menu) instead of typing when possible, label what each field needs, prefill sensible defaults, accept paste. [entering-data]
- Validate as people type, not after a long form; consider a number formatter for numeric fields. [entering-data]
- Enable Next or Continue only once the required data is there. [entering-data]
- Hide sensitive input with a secure field, and (never) prefill a password. [entering-data]

## Searching
Terminology and best practices updated (new, Jun 2026).
- If search matters, give it a primary place: a bottom toolbar, or its own tab in a tab-bar app. [searching]
- Aim for one place that searches everything; a local search can filter a distinct section. [searching]
- Show the current scope in the placeholder, a scope bar or a title. [searching]
- Offer recent searches and suggestions; if you show history, let people clear it. [searching]
- Make content searchable in Spotlight. [searching]

## Charts
- Use a chart to highlight something about the data; for plain values, consider a list or table. [charting-data]
- Keep it simple, reveal detail on request, prefer common types such as bar and line, and keep charts with a similar purpose alike. [charting-data]
- Add a title, annotation or one-line summary of the point. That doesn't replace accessibility labels for values and components. [charting-data]

## Sharing, drag and drop, files
- Put Share somewhere convenient such as a toolbar, and open the system share sheet (ShareLink); in shared editing, show the Collaboration button next to it. [collaboration-and-sharing]
- Support drag and drop as widely as possible, always with another way to do the same thing. [drag-and-drop]
- Same container moves, different container copies, between apps always copies. Prefer making a drop undoable. [drag-and-drop]
- Show a drag image after about 3 pt of movement, mark valid destinations, and show when a drop fails. [drag-and-drop]
- Save automatically: in general, avoid making people save by hand. [file-management]

## iCloud
- Work with iCloud automatically. If a choice makes sense, ask once at first open: all data or none. Avoid asking document by document. [icloud]
- iCloud unavailable: no alert needed; mention unobtrusively that changes won't reach other devices yet. [icloud]
- Consider syncing app state and settings, but only settings people want on every device. [icloud]
- Warn and confirm before deleting a document, because it disappears from every device. [icloud]
- Avoid filling iCloud with app resources or content you can regenerate, and be picky about the Documents folder: it is backed up to iCloud. [icloud]

## Widgets
Apple HomeView added (new, Oct 2026).
- One simple idea tied to the app's main purpose. A widget that only repeats the app icon adds little. [widgets]
- Prefer content that changes through the day; if it can go stale, consider saying when it was last updated. Widgets don't do real time; for that, consider Live Activities. [widgets]
- Avoid stretching a small layout to fill a bigger size; one well-suited size matters more than having all of them. [widgets]
- A tap opens the matching place in the app, not just the app. Buttons and toggles do simple related tasks; avoid app-like layouts; an inline accessory has only one tap target. [widgets]
- Margins: 16 pt for most widgets; 11 pt can work for tighter groupings. Match inner corners with ContainerRelativeShape. [widgets]
- Text: in general 11 pt or larger, real text and never rasterised, preferably system font and SF Symbols. Dynamic Type runs from Large to AX5. [widgets]
- Support light and dark, and don't rely on colour for meaning: people can choose clear or tinted, which desaturates content by default. Set accent and primary groups. Consider full-colour images only for media such as album art. [widgets]
- Lock Screen (vibrant rendering): full-opacity content in opaque greys, white or light grey for the most important, not white with transparency. Check it at Always-On luminance. [widgets]
- A Lock Screen widget gives information; don't treat it as one more launcher. [widgets]
- StandBy scales up the small widget with its background removed: mark the background removable, enlarge text, limit rich images and colour as meaning. Low light turns it red. [widgets]
- Avoid an element inside the app that looks like the widget but doesn't act like it. [widgets]
- Gallery: a realistic preview, and one description for all sizes that starts with a verb and doesn't say "This widget shows". Placeholders mix static parts with semi-opaque shapes. [widgets]
- iPhone sizes in pt, screen: small / medium / large; circular / rectangular / inline. [widgets]
  - 430x932 and 428x926: 170x170 / 364x170 / 364x382; 76x76 / 172x76 / 257x26 [widgets]
  - 414x896: 169x169 / 360x169 / 360x379; 76x76 / 160x72 / 248x26 [widgets]
  - 393x852 and 390x844: 158x158 / 338x158 / 338x354; 72x72 / 160x72 / 234x26 [widgets]
  - 375x812 and 360x780: 155x155 / 329x155 / 329x345; 72x72 / 157x72 / 225x26 [widgets]
  - 375x667: 148x148 / 321x148 / 321x324; 68x68 / 153x68 / 225x26 [widgets]
  - For 414x736, 320x568, iPad and Mac, see the page's Specifications. [widgets]
- Reviewer note: the table has no row for 402x874, 420x912 or 440x956 screens; measure those on a device or simulator.

## Live Activities
Limited-width layouts and new specifications (new, Oct 2026).
- For something with a clear start and end, of no more than eight hours. [live-activities]
- All four presentations are required (must): compact, minimal, expanded, Lock Screen. [live-activities]
- No ads or promotions. Avoid sensitive details: show a harmless summary. [live-activities]
- Limited width, such as the Dynamic Island in landscape: compact and minimal fit a 28 pt circle; use an abbreviation or graphic, or a leading view alone (new, Oct 2026). [live-activities]
- Compact: leading and trailing read as one piece, are similar in width, sit snug against the camera with no padding, and open the same screen. [live-activities]
- Minimal: prefer live information (time left) to a bare logo. Expanded: keep the same relative placement. [live-activities]
- Text is medium weight or heavier; small text sparingly. A logo has no container, and don't use the whole app icon. [live-activities]
- Lock Screen: standard margin 14 pt, not a copy of a notification layout; check contrast in Dark Mode, Always-On and the red Night Mode tint, and the generated dismiss button's colour. [live-activities]
- Only the Lock Screen presentation can have a custom background colour; the Dynamic Island is opaque black. [live-activities]
- Prefer one interactive element at most, for essential actions; a tap opens the related detail. [live-activities]
- Update only when something changed, alert only for essentials, and don't also send a push for the same update. [live-activities]
- End it as soon as the event ends. It can stay up to four hours on the Lock Screen; 15 to 30 minutes is usually enough. [live-activities]
- Let people turn it off in the app, and offer an App Shortcut that starts it. Animations last two seconds at most. [live-activities]
- Sizes in pt: compact side 62.33x36.67 (430x932 screen) or 52.33x36.67 (393x852); minimal 36.67-45 wide by 36.67; expanded and Lock Screen 408 or 371 wide, 84-160 high. [live-activities]

## App Shortcuts, Siri, snippets
- Up to 10 App Shortcuts per app, for the most common and important tasks, most useful first. Not supported in macOS (App Intents actions are). [app-shortcuts]
- Consider app schemas first where the app's domain has them; App Shortcuts are for what schemas don't cover (new, Jun 2026). [app-shortcuts]
- Phrases are short and include the app name; one optional parameter at most, with predictable values. [app-shortcuts]
- Put all critical information in the full dialogue, for AirPods and HomePod. Consider an occasional tip in the app that a shortcut exists. [app-shortcuts]
- Siri: specific, brief replies without the app name, humour or adverts, that make sense by ear alone. [siri]
- Call it Siri, not "she" or "he"; (never) imitate Siri or Apple. In French the phrase is "Dis Siri". [siri]
- Snippet custom view: no taller than 400 pt, legible in light and dark; link into the app for more. [snippets]
- Snippet confirm button names the action ("Order", not "OK"; the default is "Continue"). Prefer leaving the dialogue text out and letting the view say it (new, Jun 2026). [snippets]

## Controls, Action button, quick actions
- Controls: offer actions that help without opening the app; the symbol has to work alone, as the Lock Screen shows nothing else. Toggles need an on and an off symbol. [controls]
- Keep a control's state current; consider redacting title and value when locked, and require authentication for security actions. Action button hint text starts from a verb. [controls]
- Action button (iPhone): essential functions; no need for one that opens the app, as the system has it. Labels of three words at most: verb first, present tense, title-style capitals, no articles or prepositions. [action-button]
- Home Screen quick actions: up to four, and people expect at least one useful one. Short titles without the app name, an SF Symbol preferred, no emoji. Dynamic ones change predictably. [home-screen-quick-actions]

## Generative AI
Refining results, progress feedback and model choice updated (new, Jun 2026).
- Say where AI is used; (never) let people think a human wrote or is saying it. [generative-ai]
- Warn that generated content can contain errors, and avoid it where a made-up fact could harm someone. [generative-ai]
- Put Edit, Undo, Retry or similar beside the result, and show that a correction took effect. [generative-ai]
- Ask before using personal data, use the minimum, always offer an opt-out, and say what goes to a server, is stored or is used for training. [generative-ai]
- Generally confirm before a significant action; avoid automating deletions and purchases. [generative-ai]
- While generating, consider saying what is happening ("Summarizing key themes"), not "Processing…"; on failure, explain plainly and give a next step. [generative-ai]

## Keyboard, focus and pointer (iPad and Mac)
- Support Full Keyboard Access where possible. iPadOS: avoid adding your own keyboard navigation for buttons, segmented controls and switches; that is Full Keyboard Access's job. [keyboards]
- In general, don't repurpose standard shortcuts. Make custom ones only for the most frequent commands. [keyboards]
- Prefer Command as the main modifier, Shift second, Option sparingly; avoid Control. List them as Control, Option, Shift, Command. [keyboards]
- Use system focus effects and avoid moving focus without the person's action. In general, a ring for text and search fields, a highlight for list rows. [focus-and-selection]
- iPadOS pointer: about 12 pt of padding around elements with a bezel and 24 pt around those without; no gaps between hit regions in a bar. [pointing-devices]
- macOS with touch (new, Oct 2026): essential controls shown only on hover also appear when their area is tapped, and sit in a context menu. [pointing-devices]

## App Clips
- Let people finish the task or demo without installing the full app. [app-clips]
- One linear flow with no tab bar, settings, splash screen or wait at launch; avoid asking for an account first. [app-clips]
- Not solely for marketing, and no ads. Suggest the full app when a task ends or at a natural pause, not repeatedly. [app-clips]

## Where the pages pull against each other
- Reviewer note: the widgets page says Mac tints accented content, but its rendering table lists accented as not supported on Mac. Check on a Mac before raising it. [widgets]
- Reviewer note: iCloud asks for a warning before deleting a document; feedback says not to warn when deletion is the expected result. Treat synced documents as the exception. [icloud] [feedback]
