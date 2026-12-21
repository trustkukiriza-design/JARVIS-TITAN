"""J.A.R.V.I.S. TITAN entry point."""
import argparse
from jarvis_titan.assistant import Assistant
from jarvis_titan.dashboard import run_dashboard
from jarvis_titan.voice_windows import run_voice


def main():
    parser = argparse.ArgumentParser(description="J.A.R.V.I.S. TITAN")
    parser.add_argument("mode", nargs="?", default="terminal",
                        choices=("terminal", "dashboard", "voice"))
    args = parser.parse_args()

    if args.mode == "dashboard":
        run_dashboard()
    elif args.mode == "voice":
        run_voice()
    else:
        Assistant().run()


if __name__ == "__main__":
    main()
