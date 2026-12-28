# Agent skills

## Walk Me Through

Review a pull request or explore a design one step at a time. The guide maps the change, follows a concrete example and pauses for one question at a time.

### Install

Install Git and Node.js with `npx`, then run the command below and choose your coding agents when prompted. No GitHub account is required to install the skill. Reviewing a private PR still requires access to that project.

```sh
npx skills add UpdatingSG/agent-skills --skill walk-me-through -g
```

This installs the skill for your user across projects. Start a new agent session in your project and try one of these prompts.

- In Codex, try `$walk-me-through PR 482` with a real PR number or URL.
- For a design, try “Use walk-me-through to explain what happens if our worker crashes after sending an email.”

Say “map” to see the route, “go deeper” for more detail or “next” to move on.

### Resume a review

For committed changes, the [progress helper](skills/walk-me-through/scripts/progress.py) uses Python 3 and Git with both revisions available locally. Say “I reviewed src/worker.py in full” to confirm a file. Moving to the next step leaves it pending. Confirmations stay in local Git metadata and reset when the comparison changes. For remote-only or uncommitted changes, save the checkpoint from chat.

### Update

```sh
npx skills update walk-me-through -g
```

The [walkthrough](skills/walk-me-through/SKILL.md) works independently. Related skills from [mattpocock/skills](https://github.com/mattpocock/skills) are optional.

## License

[MIT](LICENSE)
