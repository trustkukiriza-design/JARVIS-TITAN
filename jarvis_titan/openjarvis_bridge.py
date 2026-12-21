"""Optional adapter to the upstream OpenJarvis CLI.

TITAN stays independent and lightweight. If the upstream 'jarvis' command is
installed and configured, this adapter can delegate a prompt to it.
"""
import shutil
import subprocess


def available():
    return shutil.which("jarvis") is not None


def ask(prompt, timeout=90):
    executable = shutil.which("jarvis")
    if not executable:
        return None
    if not prompt.strip():
        return "Tell me what you want the AI engine to do."
    try:
        result = subprocess.run(
            [executable, "ask", prompt],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return "The OpenJarvis request timed out."
    except OSError as exc:
        return "Could not start OpenJarvis: " + str(exc)
    output = (result.stdout or "").strip()
    if result.returncode != 0:
        return "OpenJarvis returned an error:\n" + output
    return output or "OpenJarvis returned an empty response."
