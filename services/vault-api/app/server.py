import base64
import hashlib
import hmac
import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse


JWT_SECRET = os.environ["GHOSTCORP_JWT_SECRET"].encode("utf-8")
JWT_ALGORITHM = "HS256"

MASTER_KEY_PART = os.environ["GHOSTCORP_MASTER_KEY_PART"]


def base64url_decode(value):
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


def validate_token(token):
    try:
        parts = token.split(".")

        if len(parts) != 3:
            return False

        encoded_header, encoded_payload, encoded_signature = parts

        header = json.loads(base64url_decode(encoded_header))
        payload = json.loads(base64url_decode(encoded_payload))

        if header.get("alg") != JWT_ALGORITHM:
            return False

        signing_input = (
            encoded_header + "." + encoded_payload
        ).encode("ascii")

        expected_signature = hmac.new(
            JWT_SECRET,
            signing_input,
            hashlib.sha256
        ).digest()

        supplied_signature = base64url_decode(encoded_signature)

        if not hmac.compare_digest(
            expected_signature,
            supplied_signature
        ):
            return False

        if payload.get("role") != "backup-admin":
            return False

        expiry = payload.get("exp")

        if not isinstance(expiry, (int, float)):
            return False

        if expiry <= time.time():
            return False

        return True

    except Exception:
        return False


class VaultHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data, indent=4).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/health":
            self.send_json(200, {
                "service": "GhostCorp Vault",
                "status": "online"
            })
            return

        if path != "/restore":
            self.send_json(404, {
                "error": "Endpoint not found"
            })
            return

        authorization = self.headers.get("Authorization", "")

        if not authorization.startswith("Bearer "):
            self.send_json(401, {
                "error": "Bearer token required"
            })
            return

        token = authorization[7:].strip()

        if not validate_token(token):
            self.send_json(403, {
                "error": "Invalid token or insufficient privileges"
            })
            return

        self.send_json(200, {
            "status": "authorized",
            "role": "backup-admin",
            "master_key_part": MASTER_KEY_PART
        })

    def log_message(self, format_string, *args):
        print("[Vault]", format_string % args)


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("0.0.0.0", 8000),
        VaultHandler
    )

    print("[+] GhostCorp Vault API listening on port 8000")
    print("[+] Concurrent request handling enabled")

    server.serve_forever()
