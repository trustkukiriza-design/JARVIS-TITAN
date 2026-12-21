# J.A.R.V.I.S. TITAN

A lightweight, offline-first personal assistant hub designed around Windows 10, low-memory computers, and 32-bit Python. The core uses only the Python standard library.

**Repository:** https://github.com/trustkukiriza-design/JARVIS-TITAN

## What works in this starter release

- Terminal assistant with a command router and help system
- Local SQLite notes and task storage
- Safe arithmetic calculator (AST allow-list; no arbitrary eval)
- Open websites and search the web in the default browser
- Launch common Windows applications and open local folders/files
- Basic system information
- Optional Windows speech recognition and text-to-speech through the built-in .NET System.Speech assembly
- Local browser dashboard with a floating orb, served only on 127.0.0.1
- Optional adapter for an independently installed OpenJarvis CLI
- Automated unit tests

## Hardware-conscious design

The core does not require an AI model, cloud API, Node.js, Rust, or third-party Python packages. This is intentional: the target machine is Windows 10, 2 GB RAM, and 32-bit Python. The assistant remains useful offline; optional online search simply opens the browser.

The browser orb is a local dashboard control, not a system-wide desktop overlay. Voice recognition depends on Windows speech components and a configured microphone; it is optional and may not be available on every Windows installation.

## Requirements

- Windows 10 (recommended); other platforms can run the terminal core
- Python 3.8+ (the project avoids architecture-specific wheels)
- 2 GB RAM target; keep other applications closed for best responsiveness

## Quick start on Windows

1. Download this repository as a ZIP from GitHub and extract it.
2. Open the extracted folder.
3. Double-click `scripts\\setup.bat` once.
4. Double-click `scripts\\start.bat` to launch the terminal assistant.

Or run:

```powershell
py -3 main.py
py -3 main.py dashboard
py -3 main.py voice
```

If the `py` launcher is unavailable, replace `py -3` with the path to your installed 32-bit Python executable.

## Commands

| Command | What it does |
|---|---|
| `help` | Show commands |
| `time` / `date` | Show local time/date |
| `who are you` | Identify J.A.R.V.I.S. |
| `note add <text>` | Save a note |
| `notes` | List notes |
| `note delete <id>` | Delete a note |
| `task add <text>` | Add a task |
| `tasks` | List open tasks |
| `task done <id>` | Complete a task |
| `task delete <id>` | Delete a task |
| `calc <expression>` | Calculate safe arithmetic |
| `open <app-or-path>` | Open an allowed app or local path |
| `search <query>` | Search the web in the default browser |
| `ai <prompt>` | Delegate to the optional OpenJarvis CLI |
| `system` | Show basic system details |
| `dashboard` | Start the local web hub |
| `voice` | Start optional Windows voice mode |
| `exit` | Close J.A.R.V.I.S. |

## Dashboard

Run `python main.py dashboard`, then open the local address printed in the terminal (normally http://127.0.0.1:8765). The dashboard provides a compact orb-style control, command input, and quick access to notes/tasks. It is not exposed to your network.

## Privacy and safety

- Notes and tasks are stored locally in `data/jarvis.db`.
- No telemetry or background network requests are built into the core.
- The dashboard binds to loopback only.
- App launching is limited to a small allow-list; arbitrary shell commands are not executed.
- Do not put passwords, API keys, or private tokens into notes or source files.

## OpenJarvis relationship

This project takes inspiration from the local-first agent architecture and energy-conscious design goals of [OpenJarvis](https://github.com/open-jarvis/OpenJarvis), an Apache-2.0 project from Stanford's Scaling Intelligence Lab. TITAN includes an optional adapter that can delegate prompts to an independently installed OpenJarvis CLI. OpenJarvis's current full stack has requirements (including supported 64-bit Python versions, Rust/native components, and additional services) that do not fit this machine's 32-bit Python / 2 GB RAM target. TITAN therefore keeps a small independent standard-library core. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [docs/openjarvis.md](docs/openjarvis.md).

## Development

Run tests:

```powershell
python -m unittest discover -s tests -v
```

No dependency installation is required.

## Current scope

This is a functional lightweight foundation, not a finished autonomous AI with unrestricted computer control. A connected LLM when the upstream adapter is available, a full system-wide desktop overlay, advanced speech-to-text, and deeper OpenJarvis runtime integration remain future work and are not claimed as implemented.
