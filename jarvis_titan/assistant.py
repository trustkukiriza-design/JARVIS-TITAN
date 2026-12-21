"""Command-driven assistant core."""
from .calculator import calculate
from .storage import Storage
from . import tools
from . import openjarvis_bridge


class Assistant:
    def __init__(self, storage=None):
        self.storage = storage or Storage()

    def handle(self, text):
        raw = (text or "").strip()
        if not raw:
            return "I am listening."
        lower = raw.lower()

        if lower in ("exit", "quit", "shutdown"):
            return "__EXIT__"
        if lower in ("help", "commands"):
            return self.help_text()
        if lower in ("who are you", "who are you?"):
            return "I am J.A.R.V.I.S. TITAN, your lightweight personal assistant."
        if lower == "time":
            return "Local time: " + tools.local_time()
        if lower == "date":
            return "Today is " + tools.local_date()
        if lower == "system":
            return tools.system_info()
        if lower == "notes":
            rows = self.storage.list_notes()
            return "\n".join("#{}  {}".format(r[0], r[1]) for r in rows) or "No notes yet."
        if lower == "tasks":
            rows = self.storage.list_tasks(include_done=True)
            return "\n".join(
                "[{}] {} {}".format("x" if r[2] else " ", r[0], r[1])
                for r in rows) or "No tasks yet."

        if lower.startswith("note add "):
            body = raw[9:].strip()
            if not body:
                return "Add some text after 'note add'."
            return "Saved note #{}.".format(self.storage.add_note(body))
        if lower.startswith("note delete "):
            return self._delete("note", raw[12:], self.storage.delete_note)
        if lower.startswith("task add "):
            body = raw[9:].strip()
            if not body:
                return "Add some text after 'task add'."
            return "Created task #{}.".format(self.storage.add_task(body))
        if lower.startswith("task done "):
            return self._delete("task", raw[10:], self.storage.complete_task,
                                success="Task completed.")
        if lower.startswith("task delete "):
            return self._delete("task", raw[12:], self.storage.delete_task)

        if lower.startswith("calc "):
            try:
                return str(calculate(raw[5:].strip()))
            except Exception as exc:
                return "Calculator: " + str(exc)
        if lower.startswith("search "):
            return tools.search_web(raw[7:].strip())
        if lower.startswith("open "):
            try:
                return tools.open_target(raw[5:])
            except Exception as exc:
                return "Could not open that item: " + str(exc)
        if lower.startswith("ai "):
            answer = openjarvis_bridge.ask(raw[3:].strip())
            if answer is None:
                return ("OpenJarvis CLI is not installed. TITAN's local commands "
                        "still work; see docs/openjarvis.md for the optional bridge.")
            return answer
        if lower == "dashboard":
            return "Run 'python main.py dashboard' in another terminal."
        if lower == "voice":
            return "Run 'python main.py voice' to try Windows voice mode."
        return "I don't know that command yet. Type 'help' to see what I can do."

    def _delete(self, kind, raw_id, action, success=None):
        try:
            item_id = int(raw_id.strip())
        except ValueError:
            return "Please provide a numeric {} ID.".format(kind)
        if action(item_id):
            return success or "{} #{} removed.".format(kind.title(), item_id)
        return "{} not found.".format(kind.title())

    @staticmethod
    def help_text():
        return (
            "COMMANDS\n"
            "  help                  Show this help\n"
            "  time / date / system  Local time, date and system info\n"
            "  who are you           Identify J.A.R.V.I.S.\n"
            "  note add <text>       Save a note\n"
            "  notes                 List notes\n"
            "  note delete <id>      Delete a note\n"
            "  task add <text>       Add a task\n"
            "  tasks                 List tasks\n"
            "  task done <id>        Complete a task\n"
            "  task delete <id>      Delete a task\n"
            "  calc <expression>     Safe arithmetic\n"
            "  open <app-or-path>    Open an allowed app or path\n"
            "  search <query>        Search in your browser\n"
            "  ai <prompt>           Use optional OpenJarvis engine\n"
            "  dashboard / voice    Start optional modes\n"
            "  exit                  Quit"
        )

    def run(self):
        print("\nJ.A.R.V.I.S. TITAN v0.1.0")
        print("STATUS: ONLINE | MODE: LOCAL-FIRST")
        print("Type 'help' for commands. Type 'exit' to close.\n")
        while True:
            try:
                answer = self.handle(input("YOU > "))
                if answer == "__EXIT__":
                    print("J.A.R.V.I.S. shutting down.")
                    break
                print("TITAN > " + answer + "\n")
            except (KeyboardInterrupt, EOFError):
                print("\nJ.A.R.V.I.S. shutting down.")
                break
