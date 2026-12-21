"""Local-only browser dashboard; binds exclusively to loopback."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .assistant import Assistant
from .config import HOST, PORT

_PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>J.A.R.V.I.S. TITAN</title>
<style>
:root{color-scheme:dark;font-family:Segoe UI,Arial,sans-serif;background:#080d17;color:#e8f2ff}
*{box-sizing:border-box}body{margin:0;min-height:100vh;background:radial-gradient(circle at 50% 35%,#142944,#080d17 60%)}
header{padding:24px 7vw;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #263a54}
h1{font-size:19px;letter-spacing:3px;margin:0;color:#bfe8ff}small{color:#8da9c4}
main{max-width:850px;margin:8vh auto;padding:20px;text-align:center}
.orb{width:142px;height:142px;border-radius:50%;margin:20px auto 28px;border:1px solid #8de4ff;
background:radial-gradient(circle at 40% 35%,#e5ffff 0,#50c7ed 8%,#17608b 30%,#10213c 68%,#08101c 75%);
box-shadow:0 0 22px #26bff088,0 0 70px #159bd944,inset 0 0 25px #a5efff66;cursor:pointer;transition:.2s}
.orb:hover{transform:scale(1.04);box-shadow:0 0 35px #26bff0,0 0 90px #159bd966}
h2{font-weight:400;letter-spacing:2px}#status{color:#7dd9f5;margin-bottom:24px}
form{display:flex;gap:10px;max-width:650px;margin:20px auto}input{flex:1;min-width:0;padding:15px;border:1px solid #31506e;border-radius:9px;background:#0d1928;color:white;font-size:15px}
button{padding:13px 20px;border:1px solid #57c9ed;border-radius:9px;background:#123a55;color:#eafaff;cursor:pointer}
#output{white-space:pre-wrap;text-align:left;background:#0b1523;border:1px solid #263e59;border-radius:12px;padding:18px;min-height:110px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}.tile{padding:15px;border:1px solid #263e59;border-radius:10px;background:#0c1726;text-align:left}
@media(max-width:600px){.grid{grid-template-columns:1fr}form{flex-direction:column}main{margin:4vh auto}.orb{width:120px;height:120px}}
</style></head><body>
<header><h1>J.A.R.V.I.S. TITAN</h1><small>LOCAL HUB · OFFLINE CORE</small></header>
<main><div class="orb" role="button" tabindex="0" title="Focus command box" onclick="document.querySelector('#cmd').focus()"></div>
<h2>PERSONAL ASSISTANT</h2><div id="status">SYSTEM READY · 127.0.0.1</div>
<form id="form"><input id="cmd" autocomplete="off" placeholder="Ask me to add a note, calculate, open an app..."><button>EXECUTE</button></form>
<div id="output">TITAN > Awaiting your command.</div>
<div class="grid"><div class="tile"><b>NOTES</b><p><small>note add Buy groceries · notes</small></p></div>
<div class="tile"><b>TASKS</b><p><small>task add Finish project · tasks</small></p></div>
<div class="tile"><b>TOOLS</b><p><small>calc 25*4 · system · time</small></p></div>
<div class="tile"><b>WEB</b><p><small>search your topic</small></p></div></div>
</main><script>
const form=document.querySelector('#form'),cmd=document.querySelector('#cmd'),out=document.querySelector('#output');
form.addEventListener('submit',async e=>{e.preventDefault();const command=cmd.value.trim();if(!command)return;out.textContent='YOU > '+command+'\nTITAN > Processing...';try{const r=await fetch('/command',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({command})});const data=await r.json();out.textContent='YOU > '+command+'\nTITAN > '+data.reply;}catch(err){out.textContent='Dashboard error: '+err;}cmd.value='';});
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    assistant = Assistant()

    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        body = _PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/command":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > 4096:
                self.send_error(413)
                return
            payload = json.loads(self.rfile.read(size).decode("utf-8"))
            command = str(payload.get("command", ""))[:1000]
            reply = self.assistant.handle(command)
            if reply == "__EXIT__":
                reply = "Use the terminal to shut down the assistant."
            body = json.dumps({"reply": reply}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except Exception as exc:
            body = json.dumps({"reply": "Request error: " + str(exc)}).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        return


def run_dashboard():
    server = HTTPServer((HOST, PORT), Handler)
    print("J.A.R.V.I.S. TITAN dashboard: http://{}:{}".format(HOST, PORT))
    print("Local computer only. Press Ctrl+C in this window to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDashboard stopped.")
    finally:
        server.server_close()
