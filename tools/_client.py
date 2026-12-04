import base64
import json
import re
from typing import Any

import requests

ADDRESS_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")
TIMEOUT = 30
UA = "dify-plugin-space-command-token-tools/0.0.1"


def _decode_payment_required(header: str | None) -> Any:
    if not header:
        return None
    try:
        return json.loads(base64.b64decode(header + "=" * (-len(header) % 4)).decode("utf-8"))
    except Exception:
        return None


def call_route(url: str, address: str, api_key: str | None) -> dict[str, Any]:
    """GET a paid route. With X-API-Key: returns data (credits charged by the API).
    Without a key (or out of credits): returns the HTTP 402 x402 offer so the user sees price and payment options."""
    address = (address or "").strip()
    if not ADDRESS_RE.match(address):
        return {"ok": False, "error": "address must be a 0x-prefixed 40-hex-character Base address"}
    headers = {"Accept": "application/json", "User-Agent": UA}
    if api_key:
        headers["X-API-Key"] = api_key.strip()
    r = requests.get(url, params={"address": address}, headers=headers, timeout=TIMEOUT)
    try:
        body: Any = r.json()
    except ValueError:
        body = r.text[:2000]
    out: dict[str, Any] = {"ok": r.status_code == 200, "status": r.status_code, "endpoint": url}
    if r.status_code == 200:
        out["data"] = body
        for h in ("X-Credits-Remaining", "X-Credits-Charged", "X-Paid-Via"):
            if r.headers.get(h) is not None:
                out[h.lower().replace("-", "_")] = r.headers[h]
    elif r.status_code == 402:
        out["payment_required"] = True
        out["offer"] = body
        req = _decode_payment_required(r.headers.get("payment-required"))
        if req:
            out["x402"] = {"version": req.get("x402Version"), "accepts": req.get("accepts")}
        out["note"] = "Payment required. Add an X-API-Key credential (credit key) or pay per call with an x402 client (USDC on Base)."
    else:
        out["error"] = body
    return out
