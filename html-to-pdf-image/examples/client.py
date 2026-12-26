"""Run from this directory with one operation name. Python 3, no packages."""

import base64
import http.client
import json
import os
import sys
from pathlib import Path

op = sys.argv[1]
host = os.environ["RAPIDAPI_HOST"]
headers = {
    "X-RapidAPI-Host": host,
    "X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"],
    "Content-Type": "application/json",
}


def request(path, body=None):
    conn = http.client.HTTPSConnection(host, timeout=35)
    try:
        conn.request("GET" if body is None else "POST", path, body, headers)
        response = conn.getresponse()
        data = response.read()
        if response.status != 200:
            raise SystemExit(f"HTTP {response.status} {data.decode(errors='replace')}")
        return response, data
    finally:
        conn.close()


query = op in {"templates", "templates/invoice-01"}
if op == "custom-invoice":
    _, raw = request("/v1/templates/invoice-01?include_html=true")
    detail = json.loads(raw)
    if "html_example_request" not in detail:
        raise SystemExit("This API version does not provide editable HTML.")
    body = detail["html_example_request"]
    body["html"] = (
        body["html"].replace("Amount due", "Balance due").replace("#008377", "#2455a4")
    )
    response, data = request(detail["html_endpoint"], json.dumps(body).encode())
else:
    response, data = request(
        "/v1/" + op, None if query else Path(op + ".json").read_bytes()
    )
if query:
    print(json.dumps(json.loads(data), indent=2))
else:
    mime = response.getheader("Content-Type").split(";")[0]
    warnings = response.getheader("X-Doc-Warnings")
    if mime == "application/json":
        info = json.loads(data)
        mime, warnings = info["content_type"], info["warnings"]
        data = base64.b64decode(info["base64"], validate=True)
    if warnings:
        print("Check resources", warnings, file=sys.stderr)
    ext = {
        "application/pdf": "pdf",
        "image/png": "png",
        "image/jpeg": "jpeg",
        "image/webp": "webp",
    }[mime]
    path = Path(f"{op}.{ext}")
    path.write_bytes(data)
    print(path)
