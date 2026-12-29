# HIG components: reviewer's rules

Read from the live pages on 29 December 2026.

"Avoid", "prefer", "consider" and "always" carry the page's own strength; a bare imperative is plain guidance; (must) = the page itself says must, never or required. Paths are under developer.apple.com/design/human-interface-guidelines/. "(new, Jun 2026)" = the page's change log dates its latest update on that topic to then. A platform is named where a rule isn't general. "Reviewer note" = our reading, not Apple's. watchOS is in its own file.

## Buttons
- Use for an action that happens at once. For on/off, a value or a group of related choices, look at toggles, pop-up buttons and segmented controls. [buttons]
- Hit region of at least 44x44 pt as a general rule, with enough space around it to tell it from its neighbours. [buttons]
- A custom button always includes a press state. [buttons]
- Give the most likely action a prominent style, and don't have more than two prominent ones in a view. [buttons]
- Mark the preferred option by style, not size: buttons in one set of choices share a size. [buttons]
- Avoid label colours close to the content behind them, in buttons, toolbars and tab bars. Over bright, colourful content prefer the monochrome default (new, Dec 2025). [buttons] [toolbars] [tab-bars]
- Use familiar icons for familiar actions (`square.and.arrow.up` for share). Consider text where a short label is clearer. [buttons]
- Text labels: a few words, title-style capitals, and consider starting with a verb ("Add to Cart"). [buttons]
- Roles are normal, primary, cancel and destructive. Primary takes the accent colour and can answer Return; destructive takes system red. [buttons]
- Don't give the primary role to a destructive button, even when it is the likeliest choice: people press the prominent button without reading. [buttons]
- iOS, iPadOS: for an action that doesn't finish at once, show an activity indicator inside the button, optionally with a changed label ("Checkout" to "Checking out…"). [buttons]

## Toolbars
- Use for frequent commands, navigation, the title and search. For moving between areas of the app use a tab bar. [toolbars]
- Choose items deliberately and avoid crowding. iOS: only the most important actions in the main area, the rest in a More menu. [toolbars]
- Add a More menu only if you really need it, and put the less important actions there. [toolbars]
- iPadOS, macOS: the system adds the overflow menu when items don't fit. Don't build one by hand, and avoid layouts that overflow by default. [toolbars]
- Reduce custom toolbar backgrounds and tinted controls: they can interfere with system effects. Let content set the colour, and use a scroll edge effect where separation is needed. [toolbars]
- Prefer standard components; a custom one needs a corner radius concentric with the bar's. [toolbars]
- Title: say where the person is in a word or short phrase, under 15 characters. Don't use the app's name. It can be left empty if it would be redundant. [toolbars]
- iOS: use a large title to keep people oriented; it shrinks to standard on scroll and returns at the top. [toolbars]
- Use the standard Back and Close buttons with their standard symbols, not a text label saying "Back" or "Close". A custom one still has to look and behave the same everywhere in the app. [toolbars]
- Prefer simple, recognisable symbols to text for items, except actions symbols don't express well, such as Edit. [toolbars]
- Prefer symbols without borders (no outlined-circle variants): the group already provides the container. [toolbars]
- Use the `.prominent` style for a key action such as Done or Submit: one primary action only, on the trailing side. [toolbars]
- Leading edge: back, sidebar button, then title. Centre: common controls. Trailing: items that need to stay available, inspectors, search, More, and the primary action. [toolbars]
- Group by function and frequency, and aim for three groups at most. [toolbars]
- Navigation gets a section of its own, and so do Done, Close and Save: never back and forward in one capsule with tools and More. [toolbars]
- Don't put a text-labelled item in the same group as a symbol, or two text items side by side without fixed space: they read as one button. [toolbars]
- iPadOS: a toolbar and tab bar can share one row at the top; consider combining them. [toolbars]
- macOS: every toolbar item is also a menu bar command, since the toolbar can be hidden or changed. [toolbars]

## Tab bars
- Use to move between top-level sections, not to provide actions on the current view (use a toolbar). If the structure is complex, a sidebar may suit better, or a tab bar that turns into one. [tab-bars]
- Keep the tab bar visible as people move between sections; a modal covering it is the exception. [tab-bars]
- Use no more tabs than the app needs: fewer are generally easier to navigate. Reviewer note: the page gives no maximum for iPhone. [tab-bars]
- Avoid overflow: tabs that don't fit fall into a More tab, where they are harder to reach and notice. [tab-bars]
- Don't disable or hide a tab because its content is unavailable; keep it and explain why the section is empty. [tab-bars]
- Include a label on each tab, a single word whenever possible. [tab-bars]
- Consider SF Symbols, and prefer filled ones. Icons sit above labels in compact views and beside them in regular views; check both. [tab-bars]
- Keep badges for critical information. A badge is a red oval with white text: a number or an exclamation point. [tab-bars]
- iOS: the bar floats over content on Liquid Glass at the bottom. With an attached accessory (a mini player) it can minimise on scroll down, and returns on a tab tap or a scroll to the top. [tab-bars]
- iOS: a dedicated search tab goes at the trailing end. [tab-bars]
- iPadOS: the bar sits near the top, fixed or convertible to a sidebar. Prefer a tab bar for navigation, and offer the sidebar if the app is more complex. [tab-bars]
- iPadOS: let people customise tabs where there are many sections; aim for a default of five or fewer so compact and regular sizes match. [tab-bars]

## Search fields
- iOS: three homes for search: a tab, a toolbar (bottom or top), or inline with content. Pick by layout, content and navigation. [search-fields]
- Search tab, standard style: opens a landing page with the field at the top. Choose it for discovery and suggestions in an app with rich content (new, Jun 2026). [search-fields]
- Search tab, button appearance: a separate trailing button that focuses the field and raises the keyboard at once, and returns to the previous tab afterwards. Choose it for quick lookups (new, Jun 2026). [search-fields]
- iOS toolbar search: place it at the bottom if there's room, since it's easy to reach. Use the top when content at the bottom matters more or there is no bottom toolbar. [search-fields]
- Inline search: when it filters one view and its place beside the content shows its scope. Put it above the list; on scroll it can pin to the top toolbar. [search-fields]
- Use placeholder text to say what can be searched. [search-fields]
- If possible, search as the person types. Consider recent searches before typing and suggestions during it. [search-fields]
- Best results first; consider grouping them by category and letting people filter. [search-fields]
- Scope bar for clearly defined categories: default to the broader scope and let people narrow it. [search-fields]
- iPadOS, macOS: usually the toolbar's trailing side; top of the sidebar when it filters the sidebar; a sidebar or tab item when search is an area for discovery. [search-fields]
- iPadOS, macOS: in a dedicated search area consider focusing the field on arrival, except on iPad with only a virtual keyboard, where it would cover the view. [search-fields]
- iPadOS: check where search goes when the window shrinks to compact, e.g. above the content list column. [search-fields]

## Sheets
- Use for a scoped task close to the current context. For complex or long flows consider alternatives, such as a full-screen modal on iOS and iPadOS or a separate window on macOS. [sheets]
- Use a nonmodal sheet (iOS, iPadOS) when its controls affect the parent view while people keep working there, such as text formatting. [sheets]
- Never two sheets at once over the main interface: close the first before showing a second, and reopen it afterwards if needed. [sheets]
- Cancel (or Close) leaves without saving, Done finishes or saves, Back goes to the previous step. Back isn't for dismissing. [sheets]
- If there is a Done button, always pair it with Cancel or Back: Done alone suggests finishing is the only way out (new, Mar 2026). [sheets]
- Avoid showing Cancel, Done and Back together (new, Mar 2026). [sheets]
- iOS, iPadOS placement: top toolbar, with Cancel leading and Done trailing (new, Mar 2026). [sheets]
- iOS, iPadOS multistep sheets, as illustrated: Cancel leading on the first step, Back leading on later steps, Done trailing throughout and inactive until the last step (new, Mar 2026). [sheets]
- iPhone: consider the medium detent (about half height) when the key content fits there and the rest can follow. Skip it when full height is more useful, as in composing. [sheets]
- Include a grabber on a resizable sheet: it shows it can be dragged, a tap cycles the detents, and it works with VoiceOver. [sheets]
- Support swipe to dismiss. With unsaved changes, confirm with an action sheet. [sheets]
- iPadOS: prefer the page or form sheet style. [sheets]
- macOS: sheets are always modal to their window, but other app windows need to stay usable. For repeated input and results, such as find and replace, use a panel. [sheets]

## Action sheets
- Use for choices about an action the person started. Not an alert, which is usually unexpected; not a menu, which people open by choice. [action-sheets]
- Use sparingly: they interrupt. [action-sheets]
- Aim for a title that fits on one line; add a message only if necessary. [action-sheets]
- Destructive choices use the destructive style and go at the top. [action-sheets]
- Where data could be lost, provide Cancel, at the bottom. SwiftUI's confirmation dialog adds it by default. [action-sheets]
- iOS, iPadOS: avoid so many buttons that it scrolls. [action-sheets]

## Alerts
- Use for critical information people need now and can act on. For information alone prefer something inline, such as an indicator that opens more detail. [alerts]
- Avoid an alert for a common, undoable action, even a destructive one such as deleting an item. Show one for an uncommon destructive action that can't be undone. [alerts]
- Avoid alerts at app start; for a problem such as no network, consider cached or placeholder data with an unobtrusive label. [alerts]
- Contents: a title, optional text, up to three buttons; a text field only if input is needed to resolve the situation. [alerts]
- Title: what happened, in what context and why. Not "Error" or a bare code, and avoid more than two lines. [alerts]
- Full-sentence titles take sentence case and end punctuation; fragments take title case and none. [alerts]
- Neutral, approachable tone that neither blames nor hides how serious it is. Avoid text that explains the buttons. [alerts]
- Button titles: aim for one or two words, preferably verbs tied to the text ("Erase", "Reply"). Avoid "Yes" and "No"; keep "OK" for purely informational alerts. [alerts]
- The default button always goes last in a row (trailing) and first in a stack. Cancel is typically leading, or at the bottom. [alerts]
- With a destructive action include a Cancel button, always titled "Cancel" and not made the default. [alerts]
- Use the destructive style for a destructive action people didn't deliberately choose. When the alert confirms their own request (Empty Trash), the button doesn't need it. [alerts]
- To make people read, avoid any default button. A lone default button is "Done", not "Cancel". [alerts]
- iOS, iPadOS: avoid alerts that scroll; keep them short enough to survive large text sizes. [alerts]

## Popovers
- Use for a small amount of information or a few related tasks, in wide views. iOS, iPadOS: avoid them in compact views; use a full-screen modal such as a sheet. [popovers]
- Avoid a popover for a warning, which can be missed or closed by accident: use an alert. [popovers]
- Point the arrow as directly as possible at its source, and ideally don't cover the source or essential content. [popovers]
- Show one at a time. (must) Never open one popover from another; close the first. Nothing goes on top of a popover except an alert. [popovers]
- Include Close, Cancel or Done only where it adds clarity, such as leaving with or without saving. [popovers]
- Always save work when a nonmodal popover closes by an outside tap; discard only on an explicit Cancel. [popovers]
- Avoid making it bigger than its contents; animate any change of size. [popovers]

## Menus (all kinds)
- Use to offer commands without taking up space. For choices that follow an action, use an action sheet. [menus] [action-sheets]
- Labels: a verb or verb phrase, title-style capitals, no articles ("View Settings"). [menus]
- Add an ellipsis (…) when the action needs more input before it can complete. [menus]
- Show an unavailable item dimmed, and keep the menu and its submenus openable even if everything in them is unavailable. Context menus differ: see below. [menus]
- Use item icons sparingly and with purpose, for the most common actions, key features, places, devices and people's own content. No icon if none clearly fits (new, Jun 2026). [menus]
- Within a group, give every item an icon or none (new, Jun 2026). [menus]
- Prefer the important or frequent items first; group related items with separators, and keep related commands together even if some are rare. [menus]
- Watch the length: split a long menu or use a submenu. Lists people build themselves, such as bookmarks, may be long and scroll. [menus]
- Submenus sparingly, generally one level deep; past about five items consider a separate menu. Prefer a submenu to indenting. [menus]
- For state, consider one item whose label changes (Show Map / Hide Map), or a checkmark. Add a verb if the label could name a state or an action. [menus]
- iOS, iPadOS: small layout (four symbols in the top row, no labels) only for closely related actions such as Bold and Italic; medium (three symbols with short labels) for three important actions; large, a plain list, is the default. [menus]

## Pull-down buttons
- Use for commands or items tied to the button's own purpose (Add, Sort). To pick one value out of several, use a pop-up button instead. [pull-down-buttons]
- Avoid hiding all of a view's actions in one: primary actions need to be easy to find. [pull-down-buttons]
- At least three items helps the tap feel worthwhile; for one or two consider buttons or toggles. Too many slow people down. [pull-down-buttons]
- Mark destructive items (red text) and ask for confirmation: the system uses an action sheet on iOS and a popover on iPadOS. [pull-down-buttons]
- iOS, iPadOS: consider a More button for items that don't need prominence, but weigh it: the ellipsis doesn't tell people what is inside. [pull-down-buttons]

## Pop-up buttons
- Use for a flat list of mutually exclusive options, above all where space is short. For a list of actions, multiple selection or a submenu, use a pull-down button. [pop-up-buttons]
- Start with a useful default, when possible the one most people want. [pop-up-buttons]
- Let people predict the options from a label before opening it. [pop-up-buttons]
- iPadOS: in a popover or modal, consider a pop-up button rather than a disclosure indicator to a detail view when the options are few and well defined. [pop-up-buttons]

## Context menus
- Use as a shortcut to the likeliest commands for one item, not for advanced or rare ones. It is hidden, so always offer its items in the main interface too. [context-menus]
- Support context menus consistently: on similar items everywhere, not here and there. [context-menus]
- Hide unavailable items, don't dim them. On macOS Cut, Copy and Paste may show as unavailable. [context-menus]
- Aim for few items, in general no more than about three groups, and submenus one level deep. [context-menus]
- iOS, iPadOS: list destructive items last and mark them destructive. [context-menus]
- iOS, iPadOS: give an item a context menu or an edit menu, not both. [context-menus]

## Edit menus
- Use for changes to selected content. Prefer the system's menu, opened by the system's gestures; a custom copy of the same commands is redundant. [edit-menus]
- Remove or dim commands that don't apply: no Copy without a selection, no Paste with nothing to paste. [edit-menus]
- Let people select and copy content text when it makes sense, but not control labels. [edit-menus]
- Support undo and redo when possible, since edit commands run without confirmation. In general avoid extra controls that repeat them. [edit-menus]

## Activity views (share sheet)
- Open it from the Share button; avoid a second way to do the same thing. [activity-views]
- Avoid duplicating actions the sheet already has. A similar action of your own needs a distinct title ("Print Transaction"). [activity-views]
- Custom actions: prefer a verb or brief verb phrase, and avoid the company or product name. Centre a custom icon in about 70x70 pixels. [activity-views]
- Leave out activities that make no sense in the context. [activity-views]

## Lists and tables
- Use for text that people scan. For many images or widely varying sizes consider a collection; for a lot of text per item, list titles and open a detail view. [lists-and-tables]
- iOS, iPadOS: an info button only reveals more about the row. To go deeper, use the disclosure indicator (chevron). [lists-and-tables]
- iOS, iPadOS: avoid an alphabetical index in a list whose rows have trailing controls such as chevrons. [lists-and-tables]
- Selection feedback: in navigation the selected row generally stays highlighted; in a list of options it often flashes briefly and then gains a checkmark. [lists-and-tables]
- Keep row text short to limit truncation and wrapping. [lists-and-tables]
- macOS: let people resize columns, and use an outline view for hierarchy. [lists-and-tables]

## Collections
- Use for image-based content. For text, consider a list. [collections]
- Use the standard row or grid whenever possible; avoid a custom layout that confuses or draws attention to itself. [collections]
- iOS, iPadOS: keep the layout still while someone is using it, unless they asked for a change. Consider animating insert, delete and reorder. [collections]

## Disclosure controls and boxes
- Use a disclosure control to hide detail until it's relevant; keep the most-used controls visible at the top. On iOS it's DisclosureGroup. [disclosure-controls]
- Triangle, for a view or list: inward when closed, down when open, with a label saying what it hides. [disclosure-controls]
- Button, for one control: down when closed, up when open, near what it reveals, no more than one per view. [disclosure-controls]
- Use a box to set apart related content. Prefer it small against its container; for subgroups inside it consider padding and alignment, not nested boxes. [boxes]

## Segmented controls
- For a few related choices about one object, state or view. For separate sections of the app use a tab bar. [segmented-controls]
- iPhone: no more than about five segments. Wide interfaces: about five to seven. [segmented-controls]
- Don't mix segments that act with segments that show a selection. [segmented-controls]
- Prefer all text or all images, content of similar size, and equal widths. [segmented-controls]
- Labels are nouns or noun phrases in title case; a text control needs no introduction. [segmented-controls]
- macOS: in the main window area use a tab view to switch views; a segmented control suits a toolbar or inspector. [segmented-controls]

## Tab views (macOS)
- Use for closely related panes in one area. Not available on iOS and iPadOS: consider a segmented control. [tab-views]
- Avoid more than six tabs, and avoid a pop-up button for switching unless there are too many panes for tabs. [tab-views]

## Toggles
- Use for two opposing states. For a list of options use another component, such as a pop-up button. [toggles]
- iOS, iPadOS: use a switch only in a list row, where the row's content is its label. [toggles]
- iOS, iPadOS: away from lists, prefer a toggling button: an icon whose background changes when it is on. Avoid adding a label that explains it. [toggles]
- Make the two states obviously different, and avoid relying on colour alone: change fill, shape or an inner mark. [toggles]
- iOS, iPadOS: change the switch's green only if necessary, to a colour that contrasts enough with the off state. [toggles]
- macOS: checkboxes for a hierarchy or a single setting, a switch for one worth emphasising, radio buttons for two to about five exclusive options, then a pop-up button. None of them in a toolbar. [toggles]

## Pickers
- Consider for medium-to-long lists. A fairly short list suits a pull-down button; a very large one a list or table. [pickers]
- Values in a predictable order, since most are hidden. [pickers]
- Avoid moving to another screen to show it: keep it below or near the field. [pickers]
- iOS, iPadOS: use the compact date picker when space is tight. Compact, inline, wheels and automatic are the styles. [pickers]
- Consider coarser minutes, at an interval that divides evenly into 60 (such as 15). [pickers]

## Sliders and steppers
- Slider: for a value between a minimum and maximum. iOS, iPadOS: don't use one for audio volume; use a volume view. [sliders]
- Minimum on the leading side, maximum trailing; if vertical, minimum at the bottom. [sliders]
- For a wide range, consider a text field and a stepper beside the slider so people can see and set an exact value. [sliders]
- Stepper: for small changes of a few taps. It shows no value itself, so make plain which value it changes. [steppers]
- Where large changes are likely, a text field beside the stepper helps. [steppers]

## Text fields
- Use for a small, specific piece of text. For more, use a text view; on macOS consider a combo box for text plus a list of choices. [text-fields]
- Placeholder text disappears on typing, so a separate label is useful as well. [text-fields]
- Always use a secure field for sensitive data such as a password. [text-fields]
- Check at the right moment: an email address on leaving the field, a new user name or password before leaving it. [text-fields]
- Match the field's width to the expected text; stack fields vertically when possible, with even spacing and consistent widths. [text-fields]
- iOS, iPadOS: show a Clear button at the trailing end. Leading end for what the field is, trailing end for extra features. [text-fields]
- Use a number formatter for numeric data, and don't assume its format: it varies by locale. [text-fields]

## Labels and text views
- Use the system label colours by rank: label for primary, secondaryLabel for supporting text, tertiaryLabel for unavailable items, quaternaryLabel for watermarks. [labels]
- Consider making useful text selectable, such as an error message, address or serial number. [labels] [text-views]
- Text views: adopt Dynamic Type, and test with accessibility settings such as Bold Text. [text-views]

## Virtual keyboards
- Match the keyboard to the content (email, URL, number pad, decimal pad) and set the text content type. [virtual-keyboards]
- Consider a Return key that names the action, such as Search. [virtual-keyboards]
- iOS, iPadOS: use the keyboard layout guide so the keyboard doesn't cover fields or important buttons. [virtual-keyboards]
- iOS, iPadOS: controls above the keyboard relate to the current task. Use Liquid Glass there if other views do; a standard toolbar adopts it by itself. [virtual-keyboards]

## Progress indicators and gauges
- Progress is for something still running and disappears when done. A gauge shows a value within a range. [progress-indicators] [gauges]
- Use a determinate indicator when possible; use a spinner when the length is unknown. [progress-indicators]
- Report progress evenly: not a rush to 90% and then minutes stuck near the end. Keep it moving, and explain a stall. [progress-indicators]
- When possible turn an indeterminate bar into a determinate one once the length is known, but don't change from spinner to bar. [progress-indicators]
- Avoid vague captions such as "loading"; describe the task, or say nothing. [progress-indicators]
- Offer Cancel when stopping is harmless, consider Pause as well when it isn't, and warn if stopping loses progress. [progress-indicators]
- iOS, iPadOS: pull to refresh adds to automatic updates and doesn't replace them. Its title, if any, tells something about the content, not how to refresh. [progress-indicators]
- Gauges: short labels for the current value and both ends, which VoiceOver reads; consider a gradient that carries meaning. [gauges]

## Charts
- Bars compare categories or show sums over time; lines show trends; points show individual values, relationships and outliers. [charts]
- Bars generally work with a zero baseline; for other marks zero can hide real differences. Use a fixed range where minimum and maximum mean something (0 to 100%). [charts]
- State the main message in a title or subtitle; don't require interaction to reveal critical information. [charts]
- Avoid relying on colour alone: add shapes or patterns, and gaps between touching colours. [charts]
- Marks too small to tap: consider making the whole plot area the target, for scrubbing. [charts]
- Compact views: give the plot the most width and keep vertical-axis labels short. Prefer familiar steps (0, 5, 10). [charts]
- VoiceOver: label each important mark or group with context and actual values; "June 6" rather than "6/6", "60 minutes" rather than "60m"; avoid words like "rapidly". [charts]
- Consider Audio Graphs (Swift Charts gives a default), with a title and summary; hide visible axis and tick labels from assistive technologies. [charts]

## Scroll views and page controls
- Avoid nesting scroll views of the same orientation; a horizontal one inside a vertical one is fine. [scroll-views]
- Make it apparent that content scrolls, for example with part of an item showing at the edge. [scroll-views]
- Scroll edge effect: prefer the automatic style; test legibility thoroughly if you pick soft (new, Jun 2026). [scroll-views]
- Use the effect only where a scroll view runs behind floating interface elements, not as decoration, and one per view. In split views keep the panes' effects equal in height (new, Jun 2026). [scroll-views]
- iOS, iPadOS: in page-by-page mode consider a page control, and then don't show the scroll indicator on the same axis. [scroll-views]
- Page control: for an ordered, flat list of peer pages. For hierarchy or nonsequential pages consider a sidebar or split view. [page-controls]
- More than about 10 dots can't be counted at a glance: consider a grid. [page-controls]
- Centre it near the bottom. Avoid colouring the dots or using more than two indicator images. [page-controls]

## Sidebars and split views
- Sidebar: for many areas or collections where there is plenty of room. iOS, iPadOS: consider a tab bar first; `sidebarAdaptable` gives both. [sidebars]
- In general no more than two levels in a sidebar, with short group labels; for deeper hierarchies consider a split view with a content list. [sidebars]
- Consider letting people hide it (edge swipe on iPadOS), but avoid hiding it by default. [sidebars]
- Extend rich content beneath the floating sidebar, by horizontal scroll or a background extension effect. [sidebars]
- Icons use the accent colour by default; fixed colours sparingly and with a clear purpose. macOS: respect the accent colour people choose (new, Jun 2026). [sidebars]
- Split view: for several levels of hierarchy at once. iOS: prefer it in a regular environment, not a compact one (iPhone in portrait is compact). [split-views]
- Keep the selection highlighted in every pane that leads to the detail. [split-views]
- iPadOS: check narrow, compact and intermediate window widths, and that people can still move between panes. [split-views]
- macOS: set sensible minimum and maximum pane sizes, prefer the thin 1 pt divider, and offer several ways to bring back a hidden pane. [split-views]

## Windows (iPadOS, macOS)
- Windows adapt fluidly to any size. Avoid opening new ones by default; consider offering it as a command. [windows]
- Avoid custom window frames and controls. In text for people say "window", not "scene". [windows]
- iPadOS: move leading toolbar buttons inward when window controls appear, so they don't overlap. [windows]
- macOS: nothing critical along the bottom edge of a window or sidebar, which is often off screen. [windows] [sidebars]

## Status bar, images and web views
- iOS, iPadOS: keep the status bar readable, preferably with a scroll edge effect, and don't suggest that content behind it is interactive. [status-bars]
- Consider hiding it for full-screen media only for a while, with a simple gesture to bring it back; avoid hiding it permanently. [status-bars]
- Image view: only to show an image. If it is tappable, use a system button that shows the image; for an icon consider a symbol. [image-views]
- Text over an image needs good contrast, helped by a shadow or a background layer. [image-views]
- Web view: fine for a brief visit to a site; avoid rebuilding a browser. If people may visit several pages, add back and forward controls. [web-views]
- Rating indicators are a macOS component, not supported on iOS or iPadOS. They show whole symbols only. [rating-indicators]

## Where the pages pull against each other
- Unavailable commands: dim in ordinary menus [menus], hide in context menus [context-menus], either in edit menus [edit-menus]. Reviewer note: name the kind of menu before citing.
- Menu icons: "sparingly" [menus] (Jun 2026), but use familiar icons for actions [context-menus]. Reviewer note: don't fault a menu for having no icons.
- Destructive default: [buttons] rules out the primary role for any destructive button, while [alerts] accepts Return confirming a deliberate Empty Trash. Reviewer note: treat [alerts] as a narrow exception.
- Close: standard symbol, no text [toolbars]; Cancel, Close and Done are named without saying symbol or text [sheets]. Reviewer note: don't fault either form of Cancel or Done from these pages alone.
- Tab views: [tab-views] avoids "more than six" tabs, then suggests alternatives at "six or more". Reviewer note: raise it from seven.
