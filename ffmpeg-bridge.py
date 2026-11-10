from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import shutil
import subprocess
import tempfile
import threading
import uuid
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8765
ROOT = Path(__file__).resolve().parent


def run_and_cleanup(command, workdir, output_names):
    try:
        subprocess.run(command, cwd=workdir, shell=True, check=False)
        for output_name in output_names:
            source = workdir / Path(str(output_name)).name
            if source.exists():
                shutil.copy2(source, ROOT / source.name)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


class BridgeHandler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send(204, {})

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"ok": True, "service": "ffmpeg-bridge"})
            return
        self._send(404, {"ok": False, "error": "Not found"})

    def do_POST(self):
        if self.path != "/run":
            self._send(404, {"ok": False, "error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            command = payload.get("command", "")
            if not isinstance(command, str) or not command.strip():
                raise ValueError("Missing command")
            workdir = ROOT
            files = payload.get("files", [])
            output_names = payload.get("outputs", [])
            if files:
                workdir = Path(tempfile.mkdtemp(prefix="ffmpeg-studio-"))
                for item in files:
                    filename = Path(str(item.get("name", "input.bin"))).name
                    data = item.get("data", "")
                    if not data:
                        continue
                    import base64
                    (workdir / filename).write_bytes(base64.b64decode(data))
                threading.Thread(target=run_and_cleanup, args=(command, workdir, output_names), daemon=True).start()
            else:
                process = subprocess.Popen(
                    command,
                    cwd=workdir,
                    shell=True,
                    creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
                )
            self._send(202, {"ok": True})
        except (ValueError, json.JSONDecodeError) as error:
            self._send(400, {"ok": False, "error": str(error)})
        except OSError as error:
            self._send(500, {"ok": False, "error": str(error)})

    def log_message(self, format, *args):
        print(format % args)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), BridgeHandler)
    print(f"FFmpeg bridge actif sur http://{HOST}:{PORT}")
    print("Fermez cette fenêtre pour arrêter le bridge.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
