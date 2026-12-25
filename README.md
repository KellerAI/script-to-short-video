# Script to Short Video

[![CI](https://github.com/KellerAI/script-to-short-video/actions/workflows/ci.yml/badge.svg)](https://github.com/KellerAI/script-to-short-video/actions/workflows/ci.yml)

Script in, 30-second captioned vertical video out.

```text
You:   Make a short from: "Three habits that made my code reviews faster."
Agent: Script (74 words, hook in the first 2 seconds): <script>. Approve before I generate any voice?
You:   Approved.
Agent: Voice: default library voice, 1 generation, about <n> credits on your ElevenLabs account. Go?
       (after your yes) Rendered 1080x1920, 29.8 s, captions checked on sampled frames. Nothing is posted or uploaded.
```

Illustrative transcript, not a recorded run. A recorded demo replaces it before the first release.

Turns a script or idea into a 30-second 9:16 video short with voiceover and burned-in captions. You approve a roughly 75-word script first; voice uses your own ElevenLabs account. Portable Agent Plugins 1.0 package for Hermes Agent and for OpenAI Codex and the ChatGPT desktop app: one `plugin.json` and 2 skills.

## Install

Install lines pin the release payload commit. It holds every file the plugin loads; the `v0.1.0` tag adds only this pin to the README and the changelog.

Hermes Agent:

```bash
hermes plugins install KellerAI/script-to-short-video --ref d771bfac548228cb18682965166e0223ea549cd7 --no-enable
hermes plugins enable script-to-short-video
```

Portable packages stay disabled until you enable them, and enabling takes effect on your next session. Hermes namespaces portable skills by plugin. On Hermes 0.22 they load as `agent-plugin-script-to-short-video-a218e6b0:get-started`, `agent-plugin-script-to-short-video-a218e6b0:make-short`.

OpenAI Codex:

```bash
codex plugin marketplace add KellerAI/script-to-short-video --ref d771bfac548228cb18682965166e0223ea549cd7
codex plugin add script-to-short-video@kellerai-script-to-short-video
```

`codex plugin add` enables the plugin when it installs it. `codex plugin remove script-to-short-video@kellerai-script-to-short-video` uninstalls it and keeps the marketplace. Skills load in Codex as `script-to-short-video:get-started`, `script-to-short-video:make-short`. The ChatGPT desktop app reads the same `.agents/plugins/marketplace.json` format according to OpenAI's plugin documentation; it has not been tested separately here.

Tested on 2026-11-26 with Hermes Agent 0.22.0 and Codex 0.166.0: pinned install, `hermes plugins validate` and `doctor`, and the Codex marketplace listing. Skill loading and enable/disable were verified on the sibling plugin `weekly-bot-upgrade-reviewer`, which has the same package layout; they were not repeated here.

## Skills

| Skill | Use it when |
|---|---|
| `get-started` | You have just enabled the plugin. It connects your own ElevenLabs account, picks the voice and sets channels, look and credit limit. |
| `make-short` | You give a script or idea and want a 30-second vertical video with voiceover and captions. |

## What it needs

- ElevenLabs for the voiceover, using your own account and credits. Without it you get the script, a storyboard and a captions file.
- Video tools on the computer (for example ffmpeg and a headless browser). The plugin checks first and says what is missing.

## Connect ElevenLabs

Voiceover uses your own ElevenLabs account. The plugin never contains a key and you should never paste one into the chat.

1. If your host already has ElevenLabs tools connected, you are done. The plugin reads your voice list as a check.
2. Otherwise, `examples/elevenlabs-mcp.json` shows the official ElevenLabs MCP server entry for hosts that read the common `mcpServers` format. It is deliberately not a root `mcp.json`, so enabling this plugin never starts a server. Copy the entry into your host's own MCP configuration and keep the key in your host's secret store or your shell environment (`ELEVENLABS_API_KEY`), never in a file you commit.
3. In ElevenLabs, add voice ID `0F6wBri3KtnolnAMTeIU` from the Voice Library to your account, or pick another voice you have the rights to.

Check the ElevenLabs MCP server's own README for current setup; this repository does not vendor or pin it.

## What it does not do

- It does not post, schedule or upload a video.
- It does not spend credits without your approval and does not ask you to paste an API key into the chat.
- It does not invent figures, quotes or anecdotes, or use a voice you do not have the rights to.

## Disclosure

- Voice generation goes through your own ElevenLabs account and credits. The plugin contains no API key and no account access. An optional example connection config is in `examples/` and is not loaded automatically.
- Default voice: the plugin publisher's voice, Jonathan Bowe's, shared in the ElevenLabs Voice Library as voice ID `0F6wBri3KtnolnAMTeIU` (library name: Jonathan - Calm & Precise Instructor). You add it from the Voice Library to your own account and may switch to any voice you have the rights to. When the default Voice Library voice is used, the plugin publisher is paid for that use.
- No network calls of its own and no telemetry.
- Model calls are your host's own; the plugin adds none.
- Skills only: no tools, hooks, MCP servers, scripts, compiled binaries, stored credentials or telemetry.

## Privacy, Support, and Claude Directory

In compliance with Section 1.E of the Anthropic Software Directory Policy, this skills-only plugin runs locally inside your assistant, makes zero network calls to KellerAI servers, and collects zero conversation or prompt data.

Your assistant handles model calls. If you approve voice generation, your assistant sends the script to ElevenLabs through your own account.

- [Support](https://kellerai.io/contact)
- [Privacy Policy](https://kellerai.io/privacy)

## Honest limits

- Rendering needs video tools on your computer and takes time and disk space.
- Caption sync is checked by sampling, so small drift can remain.
- Some platforms require labeling AI-generated voice or video. Check each channel's current rules.
- The approval rule is an instruction to the model, not an enforced lock. Your host's approval settings are what actually block an unapproved action.

## Measured evaluation

No measured results yet. `evals/cases.md` lists the scenarios each release is scored on. Results, including failures, are published here per release.

## Development

```bash
python -m unittest discover -s tests -v
python scripts/check_plugin.py
```

Standard library only; no install needed. See `AGENTS.md`.

## License and credit

Apache-2.0. See `LICENSE` and `NOTICE`.

Built by KellerAI (https://kellerai.io). KellerAI on X: [@KellerAI_KAI](https://x.com/kellerai_kai) · Jonathan Bowe, Co-Founder & COO, on X: [@KellerAI_COO](https://x.com/KellerAI_COO) · LinkedIn: https://www.linkedin.com/in/jonathan-bowe-kellerai

KellerAI is not affiliated with or endorsed by Nous Research, xAI or OpenAI.
