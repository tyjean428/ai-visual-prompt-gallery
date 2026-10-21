"""Search CC Prompt Galaxy with the public API; Python standard library only."""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


ENDPOINT = "https://ccprompt.com/api/v1/search"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Describe the visual reference you want to find.")
    parser.add_argument("--media-type", choices=("image", "video"))
    parser.add_argument("--limit", type=int, default=6, help="Results per page, from 1 to 50.")
    parser.add_argument("--page", type=int, default=1, help="Page number, starting at 1.")
    args = parser.parse_args()
    if not args.query.strip():
        parser.error("query must not be empty")
    if not 1 <= args.limit <= 50:
        parser.error("--limit must be between 1 and 50")
    if args.page < 1:
        parser.error("--page must be at least 1")
    key = os.environ.get("CCPROMPT_API_KEY", "").strip()
    if not key:
        parser.error("Set the CCPROMPT_API_KEY environment variable before searching.")

    payload = {"query": args.query, "limit": args.limit, "page": args.page}
    if args.media_type:
        payload["mediaType"] = args.media_type
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.load(response)
    except urllib.error.HTTPError as exc:
        print(f"Search failed (HTTP {exc.code}). Check your key, input and API limits.", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError, OSError):
        print("Could not reach the search API. Check your connection and try again later.", file=sys.stderr)
        return 1
    except (ValueError, UnicodeError):
        print("The search API did not return valid JSON.", file=sys.stderr)
        return 1
    sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
