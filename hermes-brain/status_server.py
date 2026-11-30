"""Tiny status page for the Hermes brain when no dashboard password is set yet.
Stdlib only. Explains what Boss must add in Render Environment; holds no keys."""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "10000"))
PAGE = b"""<!doctype html><html><head><meta charset="utf-8"><title>Hermes brain</title></head>
<body style="font-family:sans-serif;max-width:640px;margin:40px auto;line-height:1.6">
<h1>Hermes brain is up</h1>
<p>The Hermes Agent brain is running on Render (free tier), but the dashboard is
locked until a password is set.</p>
<p><b>Next step (Boss):</b> in Render &rarr; hermes-brain &rarr; Environment, add
these two variables, then restart the service:</p>
<ul>
<li><code>HERMES_DASHBOARD_PASSWORD</code> &mdash; any password you choose (dashboard login)</li>
<li><code>GEMINI_API_KEY</code> &mdash; your Google AI Studio key (the brain; never share it)</li>
</ul>
<p>After the restart this URL becomes the real Hermes dashboard.</p>
</body></html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
