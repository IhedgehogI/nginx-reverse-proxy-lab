#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$ROOT_DIR"
docker compose up -d --build --wait --wait-timeout 180 >/dev/null

curl_retry() {
  local attempt
  for attempt in 1 2 3 4 5 6 7 8 9 10; do
    if "$@"; then
      return 0
    fi
    sleep 1
  done
  "$@"
}

location_header="$(
  curl_retry curl --silent --show-error --noproxy '*' \
    --resolve "site1.local:18200:127.0.0.1" \
    -I "http://site1.local:18200/" | tr -d '\r' | awk 'BEGIN{IGNORECASE=1} /^Location:/ {print $2}'
)"

if [[ "$location_header" != "https://site1.local:18243/" ]]; then
  printf 'unexpected redirect: %s\n' "$location_header" >&2
  exit 1
fi

curl --fail --silent --show-error --noproxy '*' \
  --resolve "site1.local:18243:127.0.0.1" \
  -k "https://site1.local:18243/about.html" | grep -q "About this lab"

flask_status="$(
  curl_retry curl --fail --silent --show-error --noproxy '*' \
    --resolve "flask.local:18200:127.0.0.1" \
    "http://flask.local:18200/api/status"
)"
python3 - "$flask_status" <<'PY'
import json
import sys

payload = json.loads(sys.argv[1])
if payload.get("app") != "flask.local":
    raise SystemExit(payload)
PY

echo_response="$(
  curl_retry curl --fail --silent --show-error --noproxy '*' \
    --resolve "flask.local:18200:127.0.0.1" \
    -X POST "http://flask.local:18200/api/echo" \
    --data "hello through nginx"
)"
python3 - "$echo_response" <<'PY'
import json
import sys

payload = json.loads(sys.argv[1])
if payload.get("echo") != "hello through nginx":
    raise SystemExit(payload)
PY

curl --fail --silent --show-error "http://127.0.0.1:18281/" | grep -q "Python socket web server"
python3 socket-client/client_basic.py 127.0.0.1 18281 / | grep -q "200 OK"
python3 socket-client/client_split.py 127.0.0.1 18281 /docs/guide.html | grep -q "Socket server guide"

printf 'verify=ok project=02-nginx-reverse-proxy http=18200 https=18243 socket=18281\n'
