# server.py
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import spacy

PORT = 5173
nlp = spacy.load("en_core_web_sm")


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/phrases":
            self._send(404, {"error": "not found"})
            return

        lyrics_path = Path("lyrics.txt")
        if not lyrics_path.exists():
            self._send(400, {"error": "lyrics.txt not found"})
            return

        text = lyrics_path.read_text(encoding="utf-8", errors="ignore")
        doc = nlp(text)

        phrases = sorted({chunk.text.lower().strip() for chunk in doc.noun_chunks if chunk.text.strip()})
        self._send(200, {"phrases": phrases})


def main():
    httpd = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Server running at http://127.0.0.1:{PORT}")
    httpd.serve_forever()


if __name__ == "__main__":
    main()