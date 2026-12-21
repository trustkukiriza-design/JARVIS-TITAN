"""Safe, small system tools for J.A.R.V.I.S. TITAN."""
import datetime
import os
import platform
import webbrowser
from urllib.parse import quote_plus

_ALLOWED_APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "file explorer": "explorer.exe",
    "explorer": "explorer.exe",
}


def local_time():
    return datetime.datetime.now().strftime("%I:%M %p")


def local_date():
    return datetime.date.today().strftime("%A, %d %B %Y")


def system_info():
    return "{} | {} | Python {}".format(
        platform.system(), platform.release(), platform.python_version())


def search_web(query):
    if not query.strip():
        return "Tell me what to search for."
    url = "https://www.google.com/search?q=" + quote_plus(query)
    webbrowser.open(url)
    return "Opened a browser search for: " + query


def open_target(target):
    key = target.strip().lower()
    if key in _ALLOWED_APPS:
        if os.name != "nt":
            return "That app shortcut is available on Windows only."
        os.startfile(_ALLOWED_APPS[key])
        return "Opening " + key + "."
    path = os.path.abspath(os.path.expanduser(target.strip().strip('"')))
    if os.path.exists(path):
        if os.name == "nt":
            os.startfile(path)
        else:
            webbrowser.open("file://" + path)
        return "Opening " + path
    return ("I can open Notepad, Calculator, Paint, File Explorer, "
            "or an existing file/folder path.")
