#!/usr/bin/env python3
"""Zero-dependency CLI for the public reAPI gateway (https://api.reapi.ai).

Examples:
  python3 scripts/reapi.py config
  python3 scripts/reapi.py models
  python3 scripts/reapi.py prices --grep claude
  python3 scripts/reapi.py spec claude-opus-5-6
  python3 scripts/reapi.py chat --model gpt-6.3-astra --prompt "Summarize this diff"
  python3 scripts/reapi.py messages --model claude-opus-5-6 --prompt "Review this SQL"
  python3 scripts/reapi.py submit images --wait --markdown \
    --json '{"model":"nano-banana-3","prompt":"matte ceramic dripper","resolution":"2k"}'
  python3 scripts/reapi.py submit videos --wait --markdown \
    --json '{"model":"seedance-2-6","prompt":"misty coastal streetcar","duration":5,"resolution":"720p"}'
  python3 scripts/reapi.py submit audio --wait --markdown \
    --json '{"model":"suno-music","version":"V6_1","custom_mode":false,"instrumental":true,"prompt":"warm lo-fi rhodes"}'
  python3 scripts/reapi.py wait task_xxx
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


DEFAULT_BASE_URL = "https://api.reapi.ai"
SITE_URL = "https://reapi.ai"
DEFAULT_USER_AGENT = "reapi-skills-cli/2.0 (+https://github.com/reAPIAI/reAPI-skills)"
SKILL_DIR = Path(__file__).resolve().parents[1]
MODELS_JSON = SKILL_DIR / "references" / "models.json"


def load_env_file() -> None:
    """Load REAPI_* values from .env without overriding existing env vars."""
    candidates = [Path.cwd() / ".env", SKILL_DIR / ".env"]
    for path in candidates:
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if not key.startswith("REAPI_"):
                continue
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


def env_api_key() -> str | None:
    return os.environ.get("REAPI_API_KEY") or os.environ.get("REAPI_KEY")


def normalize_base_url(raw: str | None) -> str:
    url = (raw or os.environ.get("REAPI_BASE_URL") or DEFAULT_BASE_URL).strip().rstrip("/")
    if url.endswith("/v1"):
        url = url[:-3]
    if url.endswith("/api"):
        url = url[:-4]
    return url


def request_user_agent() -> str:
    return os.environ.get("REAPI_USER_AGENT") or DEFAULT_USER_AGENT


def load_models() -> list[dict[str, Any]]:
    try:
        data = json.loads(MODELS_JSON.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Missing model catalog: {MODELS_JSON}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid model catalog JSON: {exc}") from exc
    models = data.get("models")
    if not isinstance(models, list):
        raise SystemExit('Invalid model catalog: expected {"models": [...]}')
    return [m for m in models if isinstance(m, dict)]


def load_payload(args: argparse.Namespace) -> dict[str, Any]:
    if args.json and args.json_file:
        raise SystemExit("Use either --json or --json-file, not both")
    if args.json_file:
        text = Path(args.json_file).read_text(encoding="utf-8")
    elif args.json:
        text = args.json
    else:
        raise SystemExit("Missing payload. Pass --json or --json-file.")
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON payload: {exc}") from exc
    if not isinstance(value, dict):
        raise SystemExit("Payload must be a JSON object")
    return value


def request_text(url: str, timeout: int = 30) -> tuple[int, str]:
    headers = {
        "Accept": "text/markdown, text/plain;q=0.9, */*;q=0.1",
        "User-Agent": request_user_agent(),
    }
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status, res.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as exc:
        raise SystemExit(f"Network error fetching {url}: {exc}") from exc


def request_json(
    method: str,
    url: str,
    api_key: str,
    payload: dict[str, Any] | None = None,
    idempotency_key: str | None = None,
    auth_mode: str = "bearer",
    extra_headers: dict[str, str] | None = None,
    timeout: int = 120,
) -> tuple[int, dict[str, str], Any]:
    body = None
    headers: dict[str, str] = {
        "Accept": "application/json, text/plain, */*",
        "Cache-Control": "no-cache",
        "User-Agent": request_user_agent(),
    }
    if auth_mode == "anthropic":
        headers["x-api-key"] = api_key
        headers["anthropic-version"] = "2023-06-01"
    else:
        headers["Authorization"] = f"Bearer {api_key}"
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if idempotency_key:
        headers["Idempotency-Key"] = idempotency_key
    if extra_headers:
        headers.update(extra_headers)

    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            text = res.read().decode("utf-8")
            data = json.loads(text) if text else None
            return res.status, dict(res.headers.items()), data
    except urllib.error.HTTPError as exc:
        text = exc.read().decode("utf-8")
        try:
            data = json.loads(text) if text else {"error": {"message": text}}
        except json.JSONDecodeError:
            data = {"error": {"message": text}}
        return exc.code, dict(exc.headers.items()), data
    except urllib.error.URLError as exc:
        raise SystemExit(f"Network error calling reAPI: {exc}") from exc


def print_json(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def task_media_urls(task: Any) -> list[tuple[str, str]]:
    if not isinstance(task, dict):
        return []
    output = task.get("output")
    if not isinstance(output, dict):
        return []

    media: list[tuple[str, str]] = []
    for key, kind in (
        ("image_urls", "image"),
        ("video_urls", "video"),
        ("audio_urls", "audio"),
    ):
        value = output.get(key)
        if isinstance(value, list):
            media.extend((kind, url) for url in value if isinstance(url, str))

    for key, kind in (
        ("image_url", "image"),
        ("video_url", "video"),
        ("audio_url", "audio"),
    ):
        value = output.get(key)
        if isinstance(value, str):
            media.append((kind, value))
    return media


def print_media_markdown(task: Any) -> None:
    media = task_media_urls(task)
    if not media:
        print_json(task)
        return

    for index, (kind, url) in enumerate(media, start=1):
        if kind == "image":
            print(f"![Generated image {index}](<{url}>)")
        elif kind == "video":
            print(f"[Generated video {index}](<{url}>)")
        else:
            print(f"[Generated audio {index}](<{url}>)")
        print()


def require_api_key(args: argparse.Namespace) -> str:
    api_key = args.api_key or env_api_key()
    if not api_key:
        raise SystemExit(
            "Missing API key. Create one at https://reapi.ai/settings/apikeys "
            "and export REAPI_API_KEY."
        )
    return api_key


ENDPOINT_PATHS = {
    "images": "/v1/images/generations",
    "videos": "/v1/videos/generations",
    "audio": "/v1/audio/generations",
    "transcriptions": "/v1/audio/transcriptions",
    "humanize": "/v1/humanize",
    "essay": "/v1/essay",
    "detect": "/v1/detect",
    "moderations": "/v1/moderations",
}
SUBMIT_KINDS = list(ENDPOINT_PATHS.keys())


def endpoint_path(kind: str) -> str:
    try:
        return ENDPOINT_PATHS[kind]
    except KeyError:
        raise SystemExit(f"Unsupported endpoint kind: {kind}")


def endpoint_for_model(model_id: str) -> str | None:
    for model in load_models():
        if model.get("id") == model_id:
            endpoint = model.get("endpoint")
            return endpoint if isinstance(endpoint, str) else None
    return None


def is_terminal(task: Any) -> bool:
    return isinstance(task, dict) and task.get("status") in {"completed", "failed"}


def wait_for_task(
    base_url: str,
    api_key: str,
    task_id: str,
    interval: float,
    timeout: float,
) -> Any:
    deadline = time.monotonic() + timeout
    last: Any = None
    while True:
        status, headers, data = request_json(
            "GET", f"{base_url}/v1/tasks/{task_id}", api_key
        )
        last = data
        if status == 429:
            retry_after = headers.get("Retry-After")
            sleep_for = float(retry_after) if retry_after else interval
            time.sleep(max(1.0, sleep_for))
            continue
        if status in {500, 502, 503, 504}:
            if time.monotonic() >= deadline:
                return data
            time.sleep(interval)
            continue
        if status != 200:
            return data
        if is_terminal(data):
            return data
        if time.monotonic() >= deadline:
            return {
                "status": "timeout",
                "message": f"Timed out waiting for task {task_id}",
                "last": last,
            }
        time.sleep(interval)


def cmd_submit(args: argparse.Namespace) -> int:
    api_key = require_api_key(args)
    base_url = normalize_base_url(args.base_url)
    payload = load_payload(args)
    url = base_url + endpoint_path(args.kind)
    status, _headers, data = request_json(
        "POST", url, api_key, payload, idempotency_key=args.idempotency_key
    )
    if status < 200 or status >= 300:
        print_json(data)
        return 1
    if not args.wait:
        print_json(data)
        return 0
    if not isinstance(data, dict) or not isinstance(data.get("id"), str):
        print_json(data)
        return 1
    final = wait_for_task(
        base_url, api_key, data["id"], args.poll_interval, args.timeout
    )
    if args.markdown:
        print_media_markdown(final)
    else:
        print_json(final)
    return 0 if isinstance(final, dict) and final.get("status") == "completed" else 1


def cmd_chat(args: argparse.Namespace) -> int:
    api_key = require_api_key(args)
    base_url = normalize_base_url(args.base_url)
    if args.json or args.json_file:
        payload = load_payload(args)
    else:
        if not args.prompt:
            raise SystemExit("Pass --prompt or --json/--json-file.")
        messages: list[dict[str, str]] = []
        if args.system:
            messages.append({"role": "system", "content": args.system})
        messages.append({"role": "user", "content": args.prompt})
        payload = {
            "model": args.model,
            "messages": messages,
            "max_tokens": args.max_tokens,
        }
        if args.temperature is not None:
            payload["temperature"] = args.temperature

    status, _headers, data = request_json(
        "POST",
        f"{base_url}/v1/chat/completions",
        api_key,
        payload,
        auth_mode="bearer",
        timeout=args.timeout,
    )
    if args.text_only and status == 200 and isinstance(data, dict):
        choices = data.get("choices")
        if isinstance(choices, list) and choices:
            msg = choices[0].get("message", {})
            if isinstance(msg, dict) and isinstance(msg.get("content"), str):
                print(msg["content"])
                return 0
    print_json(data)
    return 0 if 200 <= status < 300 else 1


def cmd_messages(args: argparse.Namespace) -> int:
    api_key = require_api_key(args)
    base_url = normalize_base_url(args.base_url)
    if args.json or args.json_file:
        payload = load_payload(args)
    else:
        if not args.prompt:
            raise SystemExit("Pass --prompt or --json/--json-file.")
        payload = {
            "model": args.model,
            "max_tokens": args.max_tokens,
            "messages": [{"role": "user", "content": args.prompt}],
        }
        if args.system:
            payload["system"] = args.system

    status, _headers, data = request_json(
        "POST",
        f"{base_url}/v1/messages",
        api_key,
        payload,
        auth_mode="anthropic",
        timeout=args.timeout,
    )
    if args.text_only and status == 200 and isinstance(data, dict):
        blocks = data.get("content")
        if isinstance(blocks, list):
            parts = [
                b.get("text", "")
                for b in blocks
                if isinstance(b, dict) and b.get("type") == "text"
            ]
            if parts:
                print("\n".join(parts))
                return 0
    print_json(data)
    return 0 if 200 <= status < 300 else 1


def cmd_prices(args: argparse.Namespace) -> int:
    url = f"{SITE_URL}/model-prices.md"
    status, text = request_text(url)
    if status != 200:
        raise SystemExit(f"Failed to fetch {url} (HTTP {status})")
    if args.grep:
        needle = args.grep.lower()
        lines = [line for line in text.splitlines() if needle in line.lower()]
        print("\n".join(lines) if lines else f"No lines matched '{args.grep}'.")
    else:
        print(text)
    return 0


def cmd_spec(args: argparse.Namespace) -> int:
    slug = args.slug.strip().strip("/")
    url = f"{SITE_URL}/models/{slug}/llms.txt"
    status, text = request_text(url)
    if status != 200:
        raise SystemExit(f"Model spec not found at {url} (HTTP {status})")
    print(text)
    return 0


def cmd_config(args: argparse.Namespace) -> int:
    api_key = args.api_key or env_api_key()
    base_url = normalize_base_url(args.base_url)
    result = {
        "base_url": base_url,
        "api_key": "set" if api_key else "missing",
        "endpoints": {
            "anthropic_messages": f"{base_url}/v1/messages",
            "openai_chat": f"{base_url}/v1/chat/completions",
            "images": f"{base_url}/v1/images/generations",
            "videos": f"{base_url}/v1/videos/generations",
            "audio": f"{base_url}/v1/audio/generations",
            "transcriptions": f"{base_url}/v1/audio/transcriptions",
            "tasks": f"{base_url}/v1/tasks/{{id}}",
            "mcp": f"{base_url}/api/mcp",
        },
        "live_prices": f"{SITE_URL}/model-prices.md",
        "llms_index": f"{SITE_URL}/llms.txt",
        "docs": f"{SITE_URL}/docs",
    }
    if not api_key:
        result["how_to_get_key"] = (
            "Create a key at https://reapi.ai/settings/apikeys, "
            "then run: export REAPI_API_KEY='rk_live_xxx'"
        )
    print_json(result)
    return 0 if api_key else 1


def cmd_models(args: argparse.Namespace) -> int:
    models = load_models()
    if args.endpoint:
        models = [m for m in models if m.get("endpoint") == args.endpoint]
    if args.json:
        print_json({"models": models})
        return 0
    if not models:
        print("No models found.")
        return 0
    by_endpoint: dict[str, list[dict[str, Any]]] = {}
    for model in models:
        endpoint = str(model.get("endpoint", "unknown"))
        by_endpoint.setdefault(endpoint, []).append(model)
    for endpoint in sorted(by_endpoint):
        print(f"\n[{endpoint}]")
        for model in sorted(by_endpoint[endpoint], key=lambda m: str(m.get("id", ""))):
            print(f"  {model.get('id')} - {model.get('description', '')}")
    print(f"\nTotal: {len(models)} bundled model(s). Run `prices` for all 134+ live models.")
    return 0


def cmd_example(args: argparse.Namespace) -> int:
    for model in load_models():
        if model.get("id") == args.model:
            example = model.get("example")
            if not isinstance(example, dict):
                raise SystemExit(f"No example payload for model: {args.model}")
            if args.with_command:
                endpoint = model.get("endpoint")
                if endpoint == "messages":
                    payload = json.dumps(example, ensure_ascii=False)
                    print(f"python3 scripts/reapi.py messages --json {shlex.quote(payload)}")
                elif endpoint == "chat":
                    payload = json.dumps(example, ensure_ascii=False)
                    print(f"python3 scripts/reapi.py chat --json {shlex.quote(payload)}")
                elif endpoint in ENDPOINT_PATHS:
                    payload = json.dumps(example, ensure_ascii=False)
                    print(
                        "python3 scripts/reapi.py submit "
                        f"{shlex.quote(str(endpoint))} --wait --json {shlex.quote(payload)}"
                    )
                else:
                    raise SystemExit(f"Unsupported endpoint for model: {args.model}")
            else:
                print_json(example)
            return 0
    raise SystemExit(
        f"Unknown bundled model: {args.model}. Run `reapi.py models` or `reapi.py prices`."
    )


def cmd_submit_model(args: argparse.Namespace) -> int:
    endpoint = endpoint_for_model(args.model)
    if endpoint not in ENDPOINT_PATHS:
        raise SystemExit(
            f"Unknown or non-async model: {args.model}. For LLMs use `chat` or `messages`."
        )
    args.kind = endpoint
    payload = load_payload(args)
    if "model" in payload and payload["model"] != args.model:
        raise SystemExit("Payload model does not match submit-model argument")
    payload["model"] = args.model
    args.json = json.dumps(payload)
    args.json_file = None
    return cmd_submit(args)


def cmd_get(args: argparse.Namespace) -> int:
    api_key = require_api_key(args)
    base_url = normalize_base_url(args.base_url)
    status, _headers, data = request_json(
        "GET", f"{base_url}/v1/tasks/{args.task_id}", api_key
    )
    if args.markdown:
        print_media_markdown(data)
    else:
        print_json(data)
    return 0 if status == 200 else 1


def cmd_wait(args: argparse.Namespace) -> int:
    api_key = require_api_key(args)
    base_url = normalize_base_url(args.base_url)
    final = wait_for_task(
        base_url, api_key, args.task_id, args.poll_interval, args.timeout
    )
    if args.markdown:
        print_media_markdown(final)
    else:
        print_json(final)
    return 0 if isinstance(final, dict) and final.get("status") == "completed" else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Call the public reAPI gateway (https://api.reapi.ai)"
    )
    parser.add_argument("--api-key", help="reAPI API key; defaults to REAPI_API_KEY")
    parser.add_argument(
        "--base-url",
        help=f"API base URL; defaults to REAPI_BASE_URL or {DEFAULT_BASE_URL}",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    config = sub.add_parser("config", help="Check reAPI configuration and endpoints")
    config.set_defaults(func=cmd_config)

    models = sub.add_parser("models", help="List bundled model examples")
    models.add_argument(
        "--endpoint", choices=[*SUBMIT_KINDS, "chat", "messages"]
    )
    models.add_argument("--json", action="store_true", help="Output as JSON")
    models.set_defaults(func=cmd_models)

    prices = sub.add_parser(
        "prices", help="Fetch live pricing table from https://reapi.ai/model-prices.md"
    )
    prices.add_argument("--grep", help="Filter output lines case-insensitively")
    prices.set_defaults(func=cmd_prices)

    spec = sub.add_parser(
        "spec", help="Fetch live model llms.txt schema & pricing from reapi.ai"
    )
    spec.add_argument("slug", help="Model page slug (e.g. claude-opus-5-6, seedance-2-6)")
    spec.set_defaults(func=cmd_spec)

    example = sub.add_parser("example", help="Print an example payload")
    example.add_argument("model")
    example.add_argument(
        "--with-command",
        action="store_true",
        help="Print a ready-to-run command instead of JSON",
    )
    example.set_defaults(func=cmd_example)

    chat = sub.add_parser("chat", help="Call /v1/chat/completions (OpenAI-compatible)")
    chat.add_argument("--model", default="gpt-6.3-astra")
    chat.add_argument("--prompt", help="User message text")
    chat.add_argument("--system", help="Optional system prompt")
    chat.add_argument("--max-tokens", type=int, default=2048)
    chat.add_argument("--temperature", type=float)
    chat.add_argument("--json", help="Raw JSON payload object")
    chat.add_argument("--json-file", help="Path to JSON payload file")
    chat.add_argument("--text-only", action="store_true", help="Print reply text only")
    chat.add_argument("--timeout", type=int, default=180)
    chat.set_defaults(func=cmd_chat)

    messages = sub.add_parser(
        "messages", help="Call /v1/messages (Anthropic native Messages API)"
    )
    messages.add_argument("--model", default="claude-opus-5-6")
    messages.add_argument("--prompt", help="User message text")
    messages.add_argument("--system", help="Optional system prompt")
    messages.add_argument("--max-tokens", type=int, default=2048)
    messages.add_argument("--json", help="Raw JSON payload object")
    messages.add_argument("--json-file", help="Path to JSON payload file")
    messages.add_argument("--text-only", action="store_true", help="Print reply text only")
    messages.add_argument("--timeout", type=int, default=180)
    messages.set_defaults(func=cmd_messages)

    submit = sub.add_parser(
        "submit", help="Submit an async image, video, audio, transcription, or text task"
    )
    submit.add_argument("kind", choices=SUBMIT_KINDS)
    submit.add_argument("--json", help="Request payload JSON object")
    submit.add_argument("--json-file", help="Path to request payload JSON file")
    submit.add_argument("--idempotency-key", help="Optional Idempotency-Key header")
    submit.add_argument("--wait", action="store_true", help="Poll until terminal")
    submit.add_argument(
        "--markdown",
        action="store_true",
        help="When waiting, output generated media as markdown links/images",
    )
    submit.add_argument("--poll-interval", type=float, default=2.5)
    submit.add_argument("--timeout", type=float, default=600)
    submit.set_defaults(func=cmd_submit)

    submit_model = sub.add_parser(
        "submit-model", help="Submit by model id using its catalog endpoint"
    )
    submit_model.add_argument("model")
    submit_model.add_argument("--json", help="Request payload JSON object")
    submit_model.add_argument("--json-file", help="Path to request payload JSON file")
    submit_model.add_argument(
        "--idempotency-key", help="Optional Idempotency-Key header"
    )
    submit_model.add_argument("--wait", action="store_true", help="Poll until terminal")
    submit_model.add_argument(
        "--markdown",
        action="store_true",
        help="When waiting, output generated media as markdown links/images",
    )
    submit_model.add_argument("--poll-interval", type=float, default=2.5)
    submit_model.add_argument("--timeout", type=float, default=600)
    submit_model.set_defaults(func=cmd_submit_model)

    get = sub.add_parser("get", help="Get task status once")
    get.add_argument("task_id")
    get.add_argument(
        "--markdown", action="store_true", help="Output generated media as markdown"
    )
    get.set_defaults(func=cmd_get)

    wait = sub.add_parser("wait", help="Poll task until terminal")
    wait.add_argument("task_id")
    wait.add_argument(
        "--markdown", action="store_true", help="Output generated media as markdown"
    )
    wait.add_argument("--poll-interval", type=float, default=2.5)
    wait.add_argument("--timeout", type=float, default=600)
    wait.set_defaults(func=cmd_wait)
    return parser


def main() -> int:
    load_env_file()
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
