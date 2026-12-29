# Contributing

Thanks for wanting to help. Fixes, clearer instructions, new languages and new skills are all welcome.

## Report a problem or suggest something

[Open an issue](https://github.com/jawadamjadbajwa/content-creator-skills/issues). For a bug, include:

- the skill name and what you asked Claude to do
- what happened and what you expected
- the full error message, your operating system and your Python version

Never paste API keys, tokens or private account data into an issue.

## Send a change

1. Fork the repository and create a branch from `main`.
2. Make one change per pull request. For a new skill or a large change, open an issue first so we can agree on the idea.
3. Try the skill in Claude with a real request, and run every script you changed.
4. Open a pull request that says what changed, why, and how you tested it.

The maintainer reviews every pull request before it is merged.

## Rules for skills

- Keep the layout: `skills/<skill-name>/SKILL.md`, with `references/` for long guides and `scripts/` for tools.
- `SKILL.md` starts with a `name` that matches the folder, and a `description` that says what the skill does and when to use it.
- Write files and commands in English. Skills can still create content in any language.
- Scripts run on Python 3.9 or newer, on Windows, macOS and Linux. Use the standard library where you can, and list anything else in the README.
- Keep the three principles of this project: no invented numbers or claims, honest output, and nothing is posted or sent without the user's approval.
- Keys come from environment variables or a local file, never from the code.
- Only add images, fonts, sounds and code that you may share, and name their source and licence.

## Licence

This project uses the [MIT License](LICENSE). By contributing, you agree that your work is shared under the same licence.
