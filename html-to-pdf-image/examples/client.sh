#!/usr/bin/env bash
set -euo pipefail
op=${1:?Supply an operation}
: "${RAPIDAPI_HOST:?}" "${RAPIDAPI_KEY:?}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
args=(-sS)
case "$op" in
  templates|templates/invoice-01) ;;
  *) args+=(--data-binary "@$op.json") ;;
esac
status=$(curl --max-time 35 "https://$RAPIDAPI_HOST/v1/$op" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" -H "X-RapidAPI-Host: $RAPIDAPI_HOST" \
  -H "Content-Type: application/json" "${args[@]}" \
  -D "$tmp/headers" -o "$tmp/body" -w '%{http_code}')
if [[ "$status" != 200 ]]; then
  echo "HTTP $status" >&2
  cat "$tmp/body" >&2
  exit 1
fi
case "$op" in
  templates|templates/invoice-01) cat "$tmp/body"; echo; exit 0 ;;
esac
grep -i '^x-doc-warnings:.*RESOURCE_FAILED' "$tmp/headers" >&2 || true
type=$(awk 'tolower($1)=="content-type:" {print $2}' "$tmp/headers" | tail -1 | tr -d '\r' | cut -d\; -f1)
if [[ "$type" == application/json ]]; then
  type=$(jq -er .content_type "$tmp/body")
  jq -r '.warnings[]' "$tmp/body" >&2
  jq -er .base64 "$tmp/body" | openssl base64 -d -A > "$tmp/file"
else
  mv "$tmp/body" "$tmp/file"
fi
case "$type" in
  application/pdf|image/jpeg|image/png|image/webp) dest="$op.${type#*/}" ;;
  *) echo "Unexpected response type" >&2; exit 1 ;;
esac
test -s "$tmp/file"
mv "$tmp/file" "$dest"
echo "$dest"
