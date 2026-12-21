"""Optional Windows voice interface using built-in .NET System.Speech."""
import os
import subprocess
from .assistant import Assistant


def _powershell(script, timeout=20):
    return subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
        stderr=subprocess.STDOUT, timeout=timeout, universal_newlines=True)


def speak(text):
    if os.name != "nt":
        return
    safe = text.replace("'", "''")[:1500]
    script = ("Add-Type -AssemblyName System.Speech; "
              "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
              "$s.Speak('" + safe + "'); $s.Dispose()")
    try:
        _powershell(script, timeout=30)
    except Exception:
        pass


def listen_once():
    script = (
        "Add-Type -AssemblyName System.Speech; "
        "$r=New-Object System.Speech.Recognition.SpeechRecognitionEngine; "
        "$r.LoadGrammar((New-Object System.Speech.Recognition.DictationGrammar)); "
        "$r.SetInputToDefaultAudioDevice(); "
        "$x=$r.Recognize([TimeSpan]::FromSeconds(7)); "
        "if($x){[Console]::WriteLine($x.Text)}; $r.Dispose()"
    )
    return _powershell(script, timeout=15).strip()


def run_voice():
    if os.name != "nt":
        print("Voice mode is currently Windows-only.")
        return
    assistant = Assistant()
    print("J.A.R.V.I.S. voice mode. Say 'exit' to stop.")
    speak("J.A.R.V.I.S. online. I am listening.")
    while True:
        try:
            print("Listening...")
            phrase = listen_once()
            if not phrase:
                print("No speech detected. Try again.")
                continue
            print("YOU > " + phrase)
            reply = assistant.handle(phrase)
            if reply == "__EXIT__":
                speak("Shutting down.")
                break
            print("TITAN > " + reply)
            speak(reply)
        except KeyboardInterrupt:
            break
        except Exception as exc:
            print("Voice unavailable: {}".format(exc))
            print("Check microphone and Windows speech settings.")
            break
