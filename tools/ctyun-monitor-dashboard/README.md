# CTYun instance monitor dashboard V2

A loopback-only, read-only dashboard for CPU, memory, load, filesystems, and disk I/O. It queries the official CTYun monitoring API first and preserves approved SSH or local guest sampling as a fallback.

## Security model

- The server binds to loopback only.
- The browser receives normalized metrics, never cloud credentials or SSH secrets.
- Configuration rejects secret-like fields.
- SSH uses strict host-key checking and sends a read-only shell script over standard input.
- Password reset, Agent installation, firewall changes, service restart, and cloud writes are outside V2.

## Start

Copy `config.example.json` to a protected runtime location or `config.json`. Do not put passwords, keys, tokens, or authorization headers in it.

Set source to auto for official-API-first collection. Point to a protected mode-0600 credential file; never put credentials in dashboard configuration:

    export CTYUN_MONITOR_CREDENTIALS=/path/to/ctyun-readonly.json

The file contains access_key and secret_key fields. Then configure one approved SSH fallback mechanism:

    export CTYUN_MONITOR_SSH_ASKPASS=/path/to/approved-askpass-helper

or:

    export CTYUN_MONITOR_SSH_IDENTITY=/path/to/approved-private-key

Then start:

    python3 app.py --config /path/to/config.json --port 3990

Open `http://127.0.0.1:3990`.

## API

- `GET /api/health`: process health.
- `GET /api/snapshot`: normalized fleet snapshot and bounded trend history.
- `POST /api/refresh`: starts one extra read-only collection cycle.

## Tests

    python3 -m unittest discover -s tests -v

The fixture path `CTYUN_MONITOR_FIXTURE` is for local tests only and bypasses SSH.

## Collector modes

source auto uses the official catalogue and latest-metric API first, then falls back to the configured host collector. source official_api disables fallback. Existing guest_ssh and guest_local modes remain supported. The snapshot distinguishes region_unsupported, no_recent_data, api_error, official_api_active, and guest_fallback_active. API errors expose fixed codes only; response bodies and credentials are never returned.
