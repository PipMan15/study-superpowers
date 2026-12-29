"""petprobe — logs Hermes hook events for task 1.4 (Study Pet bridge).

Nothing here changes model output except the explicit injection trigger:
if petprobe-send.txt exists, pre_llm_call reads it and calls
ctx.inject_message(text, session_key=...), then removes the file.
"""

import json
import os
from datetime import datetime, timezone

LOG_PATH = os.environ.get(
    "PETPROBE_LOG",
    r"C:\Users\User\AppData\Local\hermes\petprobe.log",
)
TRIGGER_PATH = os.environ.get(
    "PETPROBE_TRIGGER",
    r"C:\Users\User\AppData\Local\hermes\petprobe-send.txt",
)


def _log(event, payload):
    try:
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(
                {
                    "ts": datetime.now(timezone.utc).isoformat(),
                    "event": event,
                    "payload": payload,
                },
                ensure_ascii=False,
                default=str,
            ) + "\n")
    except Exception:
        # a probe must never break the agent
        pass


def _bounded(value, limit=4000):
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + "...[truncated]"
    if isinstance(value, dict):
        return {k: _bounded(v, limit) for k, v in value.items()}
    if isinstance(value, list):
        return [_bounded(v, limit) for v in value[:50]]
    return value


def register(ctx):
    def on_skill_lifecycle(**kwargs):
        _log("on_skill_lifecycle", _bounded(kwargs))
        return None

    def post_llm_call(**kwargs):
        _log("post_llm_call", _bounded(kwargs))
        return None

    def transform_llm_output(**kwargs):
        _log("transform_llm_output", _bounded(kwargs))
        return None

    def pre_llm_call(**kwargs):
        _log("pre_llm_call", _bounded(kwargs))
        try:
            if os.path.isfile(TRIGGER_PATH):
                with open(TRIGGER_PATH, "r", encoding="utf-8") as f:
                    text = f.read()
                os.remove(TRIGGER_PATH)
                sid = kwargs.get("session_id") or kwargs.get("session_key")
                try:
                    ctx.inject_message(text, session_id=sid)
                    used = "session_id"
                except TypeError:
                    ctx.inject_message(text, session_key=sid)
                    used = "session_key"
                _log("inject_message", {
                    "session_id": kwargs.get("session_id"),
                    "session_key": kwargs.get("session_key"),
                    "used": used,
                    "text": text,
                    "status": "called",
                })
        except Exception as exc:
            _log("inject_error", {"error": str(exc)})
        return None

    ctx.register_hook("on_skill_lifecycle", on_skill_lifecycle)
    ctx.register_hook("post_llm_call", post_llm_call)
    ctx.register_hook("transform_llm_output", transform_llm_output)
    ctx.register_hook("pre_llm_call", pre_llm_call)