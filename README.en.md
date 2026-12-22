# B.A.R.T Office

**Build your own AI assistant, with a team of agents you can watch working in an office.**

[Português](README.md)

This repository is a construction kit. You give it to your AI, it asks you a few questions, and it builds an assistant with you, step by step, using the name, team and look you choose.

## What you can build

- **A main assistant** with a face, a chat and a memory.
- **A team of agents**, one per subject, running on OpenBot.
- **A live 2D and 3D office**, where each character shows what its agent is really doing.
- **Voice**: talk to it, call it by name and interrupt it.
- **Phone access**, paired once with a QR code.
- **Telegram**, to reach the team from anywhere.
- **Routines and a daily panel.**
- **Integrations** with calendar, tasks, email, code and work systems.

## How to use it

1. Download this repository.
2. Open the folder in Claude Code, Codex or another AI tool that can read and write files on your computer.
3. Paste:

> Read AGENTS.md and help me build my assistant. Speak English with me. Start with the first conversation questions, one at a time. Ask for my permission before you install anything, create accounts or use paid services.

The guides are in Portuguese. Your AI can read them and work with you in your language. It creates your project in a separate folder, so your data never goes into the kit.

## Requirements

- [Python](https://python.org/downloads) 3.10 or newer and an account with an AI provider.
- [OpenBot](https://github.com/openbot-hub/openbot), recommended for running the team.
- An image generator, [Node.js](https://nodejs.org) and [Tailscale](https://tailscale.com/download), only for the art, 3D and phone modules.

## Good to know

- The `base` folder has a minimal office that already runs. Your AI builds voice, 3D, Telegram, phone access and the assistant app by following the guides.
- An assistant with access to your computer can make mistakes. Back up your files and read the [security guide](guias/seguranca.md) first.
- OpenBot has its own license, which **does not allow commercial use**. This kit does not include or change its code.
- The base was tested on Windows. macOS and Linux have not been tested yet.

## Credits

Created by [Lucas Aires](https://github.com/lucasairess), who defined the product, the rules and the experience. The texts and the code were written with Claude Code under his direction.

The idea of sharing a reference for others to build their own assistant was inspired by the open source [Jarvis](https://github.com/adewaskar/jarvis).

This project is not affiliated with OpenBot, Anthropic, OpenAI, Telegram or Tailscale.

## License

[MIT](LICENSE).
