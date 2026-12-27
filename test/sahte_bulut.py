"""Testte gerçek sunucuya yazmamak için ed_esitle tablosunun taklidi (Supabase REST ve satır güvenliği).
Bir satırı yalnız, belirtecinin SHA-256 özeti satırın kimliğine eşit olan okuyup yazabilir."""
import hashlib, json, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse


class SahteBulut:
    def __init__(self):
        satir = self.satir = {}
        ayar = self.ayar = {"kapali": False, "yazma": 0}

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass

            def yanit(self, kod, govde=b""):
                self.send_response(kod)
                for a, d in (("Origin", "*"), ("Headers", "apikey, content-type, prefer, x-ed-anahtar"), ("Methods", "GET, POST, OPTIONS"), ("Private-Network", "true")):
                    self.send_header("Access-Control-Allow-" + a, d)
                self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(govde)))
                self.end_headers(); self.wfile.write(govde)

            def kimlik(self): return hashlib.sha256((self.headers.get("x-ed-anahtar") or "").encode()).hexdigest()
            def do_OPTIONS(self): self.yanit(204)

            def do_GET(self):
                if ayar["kapali"]: return self.yanit(503)
                k = parse_qs(urlparse(self.path).query).get("kimlik", [""])[0].removeprefix("eq.")
                self.yanit(200, json.dumps([{"veri": satir[k]}] if k in satir and k == self.kimlik() else []).encode())

            def do_POST(self):
                g = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)))
                if ayar["kapali"]: return self.yanit(503)
                if g["kimlik"] != self.kimlik(): return self.yanit(403)
                satir[g["kimlik"]] = g["veri"]; ayar["yazma"] += 1; self.yanit(201)

        self.sunucu = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.adres = f"http://127.0.0.1:{self.sunucu.server_port}"
        threading.Thread(target=self.sunucu.serve_forever, daemon=True).start()
