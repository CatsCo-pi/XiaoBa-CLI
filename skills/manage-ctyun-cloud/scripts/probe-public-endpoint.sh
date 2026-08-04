#!/usr/bin/env bash
set -uo pipefail

usage() {
  printf 'Usage: %s HOST PORT [http|https|tcp] [PATH]\n' "$0" >&2
  printf 'Environment: CONNECT_TIMEOUT_SECONDS, MAX_TIME_SECONDS, REPEAT (1-20), EXPECT_HTTP_STATUS, ALLOW_BODY_DRIFT, ALLOW_NON_PUBLIC_TARGET\n' >&2
  exit 64
}

[[ $# -ge 2 && $# -le 4 ]] || usage
host_input=$1
port=$2
mode=${3:-tcp}
path=${4:-/}

[[ "$port" =~ ^[0-9]+$ ]] && (( port >= 1 && port <= 65535 )) || {
  printf 'ERROR invalid port\n' >&2
  exit 64
}

case "$mode" in
  http|https|tcp) ;;
  *) usage ;;
esac

if [[ "$path" != /* ]]; then
  path="/$path"
fi

connect_timeout=${CONNECT_TIMEOUT_SECONDS:-8}
max_time=${MAX_TIME_SECONDS:-15}
repeat=${REPEAT:-3}
expected_status=${EXPECT_HTTP_STATUS:-200}
allow_body_drift=${ALLOW_BODY_DRIFT:-0}
allow_non_public=${ALLOW_NON_PUBLIC_TARGET:-0}

command -v python3 >/dev/null 2>&1 || {
  printf 'ERROR python3 is required\n' >&2
  exit 69
}

is_positive_number() {
  [[ "$1" =~ ^([0-9]+([.][0-9]+)?|[.][0-9]+)$ ]] &&
    python3 - "$1" <<'PY'
import sys
raise SystemExit(0 if float(sys.argv[1]) > 0 else 1)
PY
}

is_positive_number "$connect_timeout" || {
  printf 'ERROR CONNECT_TIMEOUT_SECONDS must be positive\n' >&2
  exit 64
}
is_positive_number "$max_time" || {
  printf 'ERROR MAX_TIME_SECONDS must be positive\n' >&2
  exit 64
}
[[ "$repeat" =~ ^([1-9]|1[0-9]|20)$ ]] || {
  printf 'ERROR REPEAT must be an integer from 1 to 20\n' >&2
  exit 64
}
[[ "$expected_status" =~ ^[1-5][0-9][0-9]$ ]] || {
  printf 'ERROR EXPECT_HTTP_STATUS must be one HTTP status code\n' >&2
  exit 64
}
[[ "$allow_body_drift" == 0 || "$allow_body_drift" == 1 ]] || {
  printf 'ERROR ALLOW_BODY_DRIFT must be 0 or 1\n' >&2
  exit 64
}
[[ "$allow_non_public" == 0 || "$allow_non_public" == 1 ]] || {
  printf 'ERROR ALLOW_NON_PUBLIC_TARGET must be 0 or 1\n' >&2
  exit 64
}

resolver_output=$(python3 - "$host_input" "$port" "$allow_non_public" <<'PY'
import ipaddress
import socket
import sys

raw, port, allow_non_public = sys.argv[1], int(sys.argv[2]), sys.argv[3] == "1"
if not raw or any(ord(char) < 33 or ord(char) == 127 for char in raw):
    print("ERROR HOST contains whitespace or control characters", file=sys.stderr)
    raise SystemExit(64)

if raw.startswith("[") and raw.endswith("]"):
    raw = raw[1:-1]
elif raw.startswith("[") or raw.endswith("]"):
    print("ERROR malformed bracketed HOST", file=sys.stderr)
    raise SystemExit(64)

literal = None
try:
    literal = ipaddress.ip_address(raw)
    host = literal.compressed
except ValueError:
    if any(char in raw for char in "/?#@:"):
        print("ERROR HOST contains a URL delimiter", file=sys.stderr)
        raise SystemExit(64)
    try:
        host = raw.rstrip(".").encode("idna").decode("ascii").lower()
    except UnicodeError:
        print("ERROR HOST is not a valid IDNA hostname", file=sys.stderr)
        raise SystemExit(64)
    if not host or len(host) > 253 or any(not label or len(label) > 63 for label in host.split(".")):
        print("ERROR HOST is not a valid hostname", file=sys.stderr)
        raise SystemExit(64)

try:
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
except socket.gaierror as exc:
    print(f"tcp=dns_error\ntcp_error={exc.__class__.__name__}")
    raise SystemExit(10)

addresses = []
for info in infos:
    value = ipaddress.ip_address(info[4][0]).compressed
    if value not in addresses:
        addresses.append(value)
if not addresses:
    print("tcp=dns_error\ntcp_error=NoAddress")
    raise SystemExit(10)

if not allow_non_public:
    blocked = [value for value in addresses if not ipaddress.ip_address(value).is_global]
    if blocked:
        print("target_policy=blocked_non_public")
        raise SystemExit(65)

print(f"resolved_host={host}")
print(f"selected_ip={addresses[0]}")
print(f"ip_literal={1 if literal is not None else 0}")
PY
)
resolver_rc=$?
if (( resolver_rc != 0 )); then
  printf '%s\n' "$resolver_output"
  if (( resolver_rc == 10 )); then
    printf 'tcp_probe_exit=%d\n' "$resolver_rc"
    exit 2
  fi
  exit "$resolver_rc"
fi

resolved_host=$(printf '%s\n' "$resolver_output" | sed -n 's/^resolved_host=//p')
selected_ip=$(printf '%s\n' "$resolver_output" | sed -n 's/^selected_ip=//p')
ip_literal=$(printf '%s\n' "$resolver_output" | sed -n 's/^ip_literal=//p')
[[ -n "$resolved_host" && -n "$selected_ip" && "$ip_literal" =~ ^[01]$ ]] || {
  printf 'ERROR resolver returned invalid data\n' >&2
  exit 70
}

printf 'target_host=%s\ntarget_port=%s\nmode=%s\nselected_ip=%s\n' "$resolved_host" "$port" "$mode" "$selected_ip"

tcp_result=$(python3 - "$selected_ip" "$port" "$connect_timeout" <<'PY'
import socket
import sys
import time

host, port, timeout = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
started = time.monotonic()
try:
    with socket.create_connection((host, port), timeout=timeout):
        elapsed = int((time.monotonic() - started) * 1000)
        print(f"tcp=open\ntcp_elapsed_ms={elapsed}")
except ConnectionRefusedError as exc:
    print(f"tcp=refused\ntcp_error={exc.__class__.__name__}")
    raise SystemExit(11)
except (TimeoutError, socket.timeout) as exc:
    print(f"tcp=timeout\ntcp_error={exc.__class__.__name__}")
    raise SystemExit(12)
except OSError as exc:
    print(f"tcp=os_error\ntcp_errno={exc.errno if exc.errno is not None else 'unknown'}")
    raise SystemExit(13)
PY
)
tcp_rc=$?
printf '%s\n' "$tcp_result"
if (( tcp_rc != 0 )); then
  printf 'tcp_probe_exit=%d\n' "$tcp_rc"
  exit 2
fi

[[ "$mode" == tcp ]] && {
  printf 'result=ok\n'
  exit 0
}

command -v curl >/dev/null 2>&1 || {
  printf 'ERROR curl is required for %s mode\n' "$mode" >&2
  exit 69
}

url_host=$resolved_host
if [[ "$ip_literal" == 1 && "$resolved_host" == *:* ]]; then
  url_host="[$resolved_host]"
fi
resolve_ip=$selected_ip
if [[ "$selected_ip" == *:* ]]; then
  resolve_ip="[$selected_ip]"
fi
url="${mode}://${url_host}:${port}${path}"
tmp_dir=$(mktemp -d "${TMPDIR:-/tmp}/ctyun-endpoint-probe.XXXXXX") || exit 70
trap 'rm -rf "$tmp_dir"' EXIT

curl_args=(
  --disable
  --silent
  --show-error
  --noproxy '*'
)
if [[ "$ip_literal" == 0 ]]; then
  curl_args+=(--resolve "${resolved_host}:${port}:${resolve_ip}")
fi

failures=0
for ((i=1; i<=repeat; i++)); do
  body="$tmp_dir/body.$i"
  headers="$tmp_dir/headers.$i"
  metrics=$(curl "${curl_args[@]}" \
    --output "$body" \
    --dump-header "$headers" \
    --connect-timeout "$connect_timeout" \
    --max-time "$max_time" \
    --write-out '%{http_code} %{remote_ip} %{time_connect} %{time_total} %{size_download}' \
    "$url")
  rc=$?
  if (( rc != 0 )); then
    printf 'request_%d=transport_failed curl_exit=%d\n' "$i" "$rc"
    failures=$((failures + 1))
    continue
  fi

  read -r http_code remote_ip connect_s total_s bytes <<<"$metrics"
  if ! python3 - "$remote_ip" "$selected_ip" <<'PY'
import ipaddress
import sys
raise SystemExit(0 if ipaddress.ip_address(sys.argv[1]) == ipaddress.ip_address(sys.argv[2]) else 1)
PY
  then
    printf 'request_%d=unexpected_remote_ip actual=%s expected=%s\n' "$i" "$remote_ip" "$selected_ip"
    failures=$((failures + 1))
    continue
  fi

  if ! digest=$(python3 - "$body" <<'PY'
import hashlib
import sys
value = hashlib.sha256()
with open(sys.argv[1], "rb") as handle:
    for chunk in iter(lambda: handle.read(1024 * 1024), b""):
        value.update(chunk)
print(value.hexdigest())
PY
); then
    printf 'request_%d=hash_failed\n' "$i"
    failures=$((failures + 1))
    continue
  fi
  if ! status_line=$(python3 - "$headers" <<'PY'
import sys
with open(sys.argv[1], "r", encoding="iso-8859-1") as handle:
    print(handle.readline().rstrip("\r\n"))
PY
); then
    printf 'request_%d=header_read_failed\n' "$i"
    failures=$((failures + 1))
    continue
  fi
  printf 'request_%d=http_code=%s remote_ip=%s connect_s=%s total_s=%s bytes=%s sha256=%s status_line=%q\n' \
    "$i" "$http_code" "$remote_ip" "$connect_s" "$total_s" "$bytes" "$digest" "$status_line"

  if [[ "$http_code" != "$expected_status" ]]; then
    printf 'request_%d=unexpected_http_status expected=%s actual=%s\n' "$i" "$expected_status" "$http_code"
    failures=$((failures + 1))
  fi
done

successful_bodies=$(find "$tmp_dir" -type f -name 'body.*' | wc -l | tr -d ' ')
if (( successful_bodies > 0 )); then
  if ! unique_digests=$(python3 - "$tmp_dir" <<'PY'
import glob
import hashlib
import os
import sys
values = set()
for path in glob.glob(os.path.join(sys.argv[1], "body.*")):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    values.add(value.hexdigest())
print(len(values))
PY
); then
    printf 'result=failed reason=summary_hash_failed attempts=%d\n' "$repeat"
    exit 3
  fi
else
  unique_digests=0
fi

if (( failures > 0 )); then
  printf 'result=failed failures=%d attempts=%d unique_body_digests=%s\n' "$failures" "$repeat" "$unique_digests"
  exit 3
fi

if (( unique_digests > 1 )) && [[ "$allow_body_drift" != 1 ]]; then
  printf 'result=inconsistent attempts=%d unique_body_digests=%s\n' "$repeat" "$unique_digests"
  exit 4
fi

printf 'result=ok attempts=%d unique_body_digests=%s\n' "$repeat" "$unique_digests"
