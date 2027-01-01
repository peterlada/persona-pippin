# Pippin, a persona for Claude

Pippin is a design reviewer for Apple platforms. Give it a screen, a mockup, a design canvas or a pull request, and it says what doesn't belong there, which guideline says so, and what to use instead. It reports; it never changes your code.

[![Support on Patreon](.github/patreon.svg)](https://www.patreon.com/peterlada)

## Install

In Claude Code, from a terminal:

```bash
claude plugin marketplace add peterlada/persona-pippin
claude plugin install persona-pippin@persona-pippin
```

Start a new session afterwards. There are no version numbers: every change on `main` is an update. To get the latest, run `claude plugin marketplace update persona-pippin` and then `claude plugin update persona-pippin@persona-pippin`, or turn on auto-update for the marketplace under `/plugin` in Claude Code.

## Use

Ask in your own words:

- Ask Pippin to review the settings screen in this project.
- Have Pippin look at these mockups for our watch app.
- Ask Pippin which component fits a choice between three playback speeds on iPad.

Claude then hands the work to the `persona-pippin:pippin` agent. To use Pippin in the current conversation instead, type `/persona-pippin:pippin`.

The persona is also a plain skill, in `skills/pippin/`, for Claude apps that load skills but not agents.

## What's inside

| Path | What it is |
|---|---|
| `skills/pippin/SKILL.md` | the persona: character, beliefs, how it reviews, how it reports |
| `skills/pippin/references/` | notes on the guidelines, in our own words, each rule with the page it came from |
| `skills/pippin/scripts/hig.py` | prints live pages of the guidelines as plain text, to check a rule |
| `agents/pippin.md` | a small agent that runs the persona in its own context |

## How current it is

The notes were read from Apple's live pages on 29 December 2026, and Apple changes them several times a year. Pippin checks the live page when a finding turns on one rule, if it is allowed to run commands and reach the network; the script needs `python3` and `curl`. Vision Pro and games aren't covered by the notes.

## Sources

The notes summarise Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/), which are Apple's work and copyright. They are a reviewer's aid, not a replacement: follow the link given with each finding. This project is unofficial, and is not connected with or endorsed by Apple. Apple, iPhone, iPad, Mac, Apple Watch, Apple TV, CarPlay and SwiftUI are trademarks of Apple Inc.

## Licence

[MIT](LICENSE), for the persona and the notes in this repository. It doesn't cover the guidelines they refer to.

Other personas: [Druid](https://github.com/peterlada/persona-druid), [Archie](https://github.com/peterlada/persona-archie), [Miles](https://github.com/peterlada/persona-miles), [Gustave](https://github.com/peterlada/persona-gustave), [Charlotte](https://github.com/peterlada/persona-charlotte).
