#!/usr/bin/env python3
"""
Helper CLI for creating, steering, listing, inspecting, diffing, and awaiting
Anthropic Claude Code Cloud (`claude --cloud`) sessions via the Claude CLI/TUI.

Uses `--ax-screen-reader` + PTY for clean flat-text TUI interaction and a
lightweight `git clone --shared --no-checkout` + empty sparse-checkout monitor
directory so inspecting a cloud session via `--teleport` never touches your
active working tree or branch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pty
import re
import select
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ANSI_RE = re.compile(
    r"\x1b\[[0-9;?]*[a-zA-Z]"
    r"|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)"
    r"|\x1b[@-Z\\-_]"
)
CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def clean_text(raw: str) -> str:
    text = ANSI_RE.sub("", raw)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = CONTROL_RE.sub("", text)
    return text


def run_pty(
    cmd: list[str],
    cwd: str,
    timeout: float = 20.0,
    stop_patterns: list[re.Pattern[str]] | None = None,
    auto_trust: bool = False,
) -> tuple[str, int | None]:
    """Run a command inside a PTY, returning cleaned output and exit code (if exited)."""
    master, slave = pty.openpty()
    env = {**os.environ, "TERM": "xterm-256color"}
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdin=slave,
        stdout=slave,
        stderr=slave,
        close_fds=True,
        env=env,
    )
    os.close(slave)

    buf = bytearray()
    trusted_sent = False
    autocompact_dismissed = False
    end = time.time() + timeout

    try:
        while time.time() < end:
            r, _, _ = select.select([master], [], [], 0.15)
            if r:
                try:
                    chunk = os.read(master, 8192)
                    if not chunk:
                        break
                    buf.extend(chunk)
                except OSError:
                    break

            text = clean_text(buf.decode("utf-8", "replace"))

            if auto_trust and not trusted_sent and "Yes, I trust this folder" in text:
                os.write(master, b"y")
                time.sleep(0.15)
                os.write(master, b"\r")
                trusted_sent = True
                continue

            if (
                not autocompact_dismissed
                and "Permission Required: Autocompact" in text
                and "Escape to cancel" in text
            ):
                os.write(master, b"\x1b")
                autocompact_dismissed = True
                continue

            if stop_patterns and any(p.search(text) for p in stop_patterns):
                time.sleep(0.25)
                while True:
                    r2, _, _ = select.select([master], [], [], 0.05)
                    if not r2:
                        break
                    try:
                        c2 = os.read(master, 8192)
                        if not c2:
                            break
                        buf.extend(c2)
                    except OSError:
                        break
                break

            if proc.poll() is not None:
                break
    finally:
        exit_code = proc.poll()
        if exit_code is None:
            try:
                os.write(master, b"\x1b")
                time.sleep(0.1)
            except OSError:
                pass
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()
        try:
            os.close(master)
        except OSError:
            pass

    return clean_text(buf.decode("utf-8", "replace")), exit_code


def ensure_monitor_repo(repo_cwd: str) -> str:
    """
    Create or reuse a lightweight shared git clone with an empty sparse checkout
    pointing at the same `origin` URL so `--teleport` never touches the user's
    working tree or checked-out branch.
    """
    top = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=repo_cwd,
        text=True,
    ).strip()
    origin = subprocess.check_output(
        ["git", "remote", "get-url", "origin"],
        cwd=top,
        text=True,
    ).strip()

    slug = f"{Path(top).name}-{hashlib.sha256(top.encode()).hexdigest()[:10]}"
    monitor_dir = Path.home() / ".cache" / "claude-cloud-monitor" / slug
    monitor_dir.parent.mkdir(parents=True, exist_ok=True)

    if not (monitor_dir / ".git").exists():
        if monitor_dir.exists():
            shutil.rmtree(monitor_dir)
        subprocess.check_call(
            ["git", "clone", "--shared", "--no-checkout", "-q", top, str(monitor_dir)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        subprocess.check_call(
            ["git", "remote", "set-url", "origin", origin],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        subprocess.check_call(
            ["git", "sparse-checkout", "init", "--no-cone"],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        (monitor_dir / ".git" / "info" / "sparse-checkout").write_text("!*\n")
        subprocess.check_call(
            ["git", "read-tree", "-mu", "HEAD"],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        subprocess.check_call(
            ["git", "remote", "set-url", "origin", origin],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        sparse_file = monitor_dir / ".git" / "info" / "sparse-checkout"
        if not sparse_file.exists() or sparse_file.read_text().strip() != "!*":
            subprocess.run(
                ["git", "sparse-checkout", "init", "--no-cone"],
                cwd=str(monitor_dir),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            sparse_file.write_text("!*\n")
        subprocess.run(
            ["git", "read-tree", "-mu", "HEAD"],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            ["git", "clean", "-fdq"],
            cwd=str(monitor_dir),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    return str(monitor_dir)


def parse_transcript(raw: str) -> dict[str, Any]:
    lines = raw.splitlines()
    messages: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    branch: str | None = None
    error: str | None = None

    branch_re = re.compile(r"branch ['\"]([^'\"]+)['\"]")
    stop_markers = (
        "Session resumed",
        "auto mode on",
        "effort:",
        "Select with numbers",
    )

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("Error:"):
            error = stripped
        m_br = branch_re.search(stripped)
        if m_br:
            branch = m_br.group(1)

        if stripped.startswith("you: "):
            if current:
                messages.append(current)
            current = {"role": "you", "text": stripped[5:]}
        elif stripped.startswith("claude: "):
            if current:
                messages.append(current)
            current = {"role": "claude", "text": stripped[8:]}
        elif current is not None:
            if stripped == "$" or any(stripped.startswith(m) for m in stop_markers):
                messages.append(current)
                current = None
            elif stripped:
                current["text"] += "\n" + stripped

    if current:
        messages.append(current)

    return {
        "branch": branch,
        "error": error,
        "messages": messages,
    }


def cmd_create(args: argparse.Namespace) -> int:
    cmd = ["claude", "--ax-screen-reader"]
    if args.name:
        cmd += ["--name", args.name]
    if args.model:
        cmd += ["--model", args.model]
    if args.effort:
        cmd += ["--effort", args.effort]
    if args.environment:
        cmd += ["--environment", args.environment]
    cmd += ["--cloud", args.prompt]

    out, exit_code = run_pty(
        cmd,
        cwd=args.cwd,
        timeout=args.timeout,
        stop_patterns=[re.compile(r"Resume with:\s+claude --teleport\s+\S+")],
    )

    sid_match = re.search(r"(session_[A-Za-z0-9]+)", out)
    url_match = re.search(r"(https://claude\.ai/code/\S+)", out)
    title_match = re.search(r"Created cloud session:\s*(.+)", out)

    result = {
        "ok": bool(sid_match),
        "session_id": sid_match.group(1) if sid_match else None,
        "url": url_match.group(1) if url_match else None,
        "name": title_match.group(1).strip() if title_match else args.name,
        "model": args.model,
        "effort": args.effort,
        "exit_code": exit_code,
        "raw_output": out.strip(),
    }
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


def cmd_steer(args: argparse.Namespace) -> int:
    cmd = [
        "claude",
        "-p",
        args.message,
        "--cloud",
        args.session_id,
        "--output-format",
        "json",
    ]
    proc = subprocess.run(cmd, cwd=args.cwd, capture_output=True, text=True)
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()
    if proc.returncode == 0 and stdout:
        try:
            parsed = json.loads(stdout)
            print(json.dumps(parsed, indent=2))
            return 0
        except json.JSONDecodeError:
            pass

    print(
        json.dumps(
            {
                "ok": proc.returncode == 0,
                "exit_code": proc.returncode,
                "stdout": stdout,
                "stderr": stderr,
            },
            indent=2,
        )
    )
    return proc.returncode


def cmd_list(args: argparse.Namespace) -> int:
    out, _ = run_pty(
        ["claude", "--ax-screen-reader", "--teleport"],
        cwd=args.cwd,
        timeout=args.timeout,
        stop_patterns=[re.compile(r"Select with numbers \[|Esc to cancel|No .*sessions")],
    )

    sessions = []
    item_re = re.compile(r"^(\d+)\.\s+(\S+(?:\s+ago)?)\s{2,}(.+)$")
    for line in out.splitlines():
        m = item_re.match(line.strip())
        if m:
            sessions.append(
                {
                    "index": int(m.group(1)),
                    "updated": m.group(2).strip(),
                    "title": m.group(3).strip(),
                }
            )
    if args.limit:
        sessions = sessions[: args.limit]

    print(json.dumps({"count": len(sessions), "sessions": sessions}, indent=2))
    return 0


def inspect_once(
    session_id: str, cwd: str, timeout: float, include_raw: bool = False
) -> dict[str, Any]:
    monitor_dir = ensure_monitor_repo(cwd)
    out, exit_code = run_pty(
        ["claude", "--ax-screen-reader", "--no-chrome", "--teleport", session_id],
        cwd=monitor_dir,
        timeout=timeout,
        stop_patterns=[
            re.compile(r"(?m)^\$$"),
            re.compile(r"effort: .*\n\$"),
            re.compile(r"(?m)^Error:"),
        ],
        auto_trust=True,
    )
    parsed = parse_transcript(out)

    checked_out_branch = None
    try:
        br = subprocess.check_output(
            ["git", "branch", "--show-current"],
            cwd=monitor_dir,
            text=True,
        ).strip()
        if br and br != "main":
            checked_out_branch = br
    except subprocess.CalledProcessError:
        pass

    messages = parsed["messages"]
    claude_msgs = [m for m in messages if m["role"] == "claude"]
    you_msgs = [m for m in messages if m["role"] == "you"]
    last_role = messages[-1]["role"] if messages else None

    result: dict[str, Any] = {
        "ok": parsed["error"] is None and (len(messages) > 0 or exit_code in (0, None)),
        "session_id": session_id,
        "url": f"https://claude.ai/code/{session_id}",
        "branch": parsed["branch"] or checked_out_branch,
        "monitor_dir": monitor_dir,
        "user_turns": len(you_msgs),
        "claude_turns": len(claude_msgs),
        "last_role": last_role,
        "last_claude_message": claude_msgs[-1]["text"] if claude_msgs else None,
        "messages": messages,
        "error": parsed["error"],
    }
    if include_raw:
        result["raw_output"] = out.strip()
    return result


def cmd_inspect(args: argparse.Namespace) -> int:
    result = inspect_once(args.session_id, args.cwd, args.timeout, include_raw=args.raw)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


def is_hard_error(err: str | None) -> bool:
    if not err:
        return False
    lower = err.lower()
    hard_tokens = ("not found", "unauthorized", "forbidden", "not enabled", "invalid")
    return any(t in lower for t in hard_tokens)


def cmd_wait(args: argparse.Namespace) -> int:
    deadline = time.time() + args.timeout
    pattern = re.compile(args.until_regex, re.MULTILINE) if args.until_regex else None
    pending = list(args.session_ids)
    results: dict[str, dict[str, Any]] = {}
    stable_counts: dict[str, int] = {sid: 0 for sid in pending}
    prev_snapshots: dict[str, str] = {}

    while pending:
        for sid in list(pending):
            res = inspect_once(sid, args.cwd, args.inspect_timeout)
            results[sid] = res

            if is_hard_error(res.get("error")):
                pending.remove(sid)
                continue

            if res.get("error"):
                continue

            snapshot = json.dumps(res["messages"], sort_keys=True)
            if prev_snapshots.get(sid) == snapshot and res["claude_turns"] > 0:
                stable_counts[sid] += 1
            else:
                stable_counts[sid] = 0
                prev_snapshots[sid] = snapshot

            last_claude = res.get("last_claude_message") or ""
            if pattern is not None:
                ready = bool(pattern.search(last_claude))
            elif args.min_claude_turns is not None:
                ready = res["claude_turns"] >= args.min_claude_turns
            else:
                ready = (
                    res["claude_turns"] > 0
                    and res["claude_turns"] >= res["user_turns"]
                    and res["last_role"] == "claude"
                )

            if ready and args.settle_polls > 0:
                ready = stable_counts[sid] >= args.settle_polls

            if ready:
                pending.remove(sid)

        if not pending or time.time() >= deadline:
            break
        time.sleep(args.interval)

    timed_out = len(pending) > 0
    if len(args.session_ids) == 1:
        sid = args.session_ids[0]
        payload = {"timed_out": timed_out, **results[sid]}
    else:
        payload = {
            "timed_out": timed_out,
            "pending": pending,
            "sessions": [results[sid] for sid in args.session_ids],
        }
    print(json.dumps(payload, indent=2))
    if timed_out:
        return 2
    if any(is_hard_error(results[sid].get("error")) for sid in args.session_ids):
        return 1
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    """Fetch a cloud session's remote branch in the isolated monitor repo and show commits/diff."""
    branch = args.branch
    monitor_dir = ensure_monitor_repo(args.cwd)
    if not branch:
        info = inspect_once(args.session_id, args.cwd, args.timeout)
        branch = info.get("branch")
        if not branch:
            print(
                json.dumps(
                    {"ok": False, "error": "Could not determine session branch", "info": info},
                    indent=2,
                )
            )
            return 1

    fetch = subprocess.run(
        ["git", "fetch", "origin", branch],
        cwd=monitor_dir,
        capture_output=True,
        text=True,
    )
    if fetch.returncode != 0:
        print(
            json.dumps(
                {
                    "ok": False,
                    "branch": branch,
                    "error": "Branch not pushed to origin yet (or fetch failed)",
                    "stderr": fetch.stderr.strip(),
                },
                indent=2,
            )
        )
        return 1

    base = args.base
    subprocess.run(["git", "fetch", "origin", base], cwd=monitor_dir, capture_output=True, text=True)
    log_out = subprocess.check_output(
        ["git", "log", "--oneline", f"origin/{base}..FETCH_HEAD"],
        cwd=monitor_dir,
        text=True,
    ).strip()
    stat_out = subprocess.check_output(
        ["git", "diff", "--stat", f"origin/{base}...FETCH_HEAD"],
        cwd=monitor_dir,
        text=True,
    ).strip()
    diff_out = ""
    if args.patch:
        diff_out = subprocess.check_output(
            ["git", "diff", f"origin/{base}...FETCH_HEAD"],
            cwd=monitor_dir,
            text=True,
        )

    payload: dict[str, Any] = {
        "ok": True,
        "branch": branch,
        "base": base,
        "commits": log_out.splitlines() if log_out else [],
        "diff_stat": stat_out,
    }
    if args.patch:
        payload["patch"] = diff_out
    print(json.dumps(payload, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create, steer, list, inspect, diff, and wait on Claude Code Cloud sessions."
    )
    parser.add_argument("--cwd", default=os.getcwd(), help="Repository directory")
    sub = parser.add_subparsers(dest="command", required=True)

    p_create = sub.add_parser("create", help="Create a new Anthropic Cloud session")
    p_create.add_argument("prompt", help="Initial task prompt")
    p_create.add_argument("--name", "-n", help="Display name for the session")
    p_create.add_argument(
        "--model",
        default="opus",
        help="Model alias or ID (default: opus; pass empty string to use CLI default)",
    )
    p_create.add_argument(
        "--effort",
        default="high",
        choices=["low", "medium", "high", "xhigh", "max"],
        help="Effort level (default: high; use medium for easy tasks)",
    )
    p_create.add_argument("--environment", help="Self-hosted environment ID (ccpool_...)")
    p_create.add_argument("--timeout", type=float, default=30.0)
    p_create.set_defaults(func=cmd_create)

    p_steer = sub.add_parser("steer", help="Send a follow-up / steering message to a cloud session")
    p_steer.add_argument("session_id", help="Cloud session ID (session_...) or URL")
    p_steer.add_argument("message", help="Follow-up or steering message")
    p_steer.set_defaults(func=cmd_steer)

    p_list = sub.add_parser("list", help="List recent cloud sessions for this repo")
    p_list.add_argument("--limit", type=int, default=20)
    p_list.add_argument("--timeout", type=float, default=15.0)
    p_list.set_defaults(func=cmd_list)

    p_inspect = sub.add_parser(
        "inspect",
        help="Read a cloud session transcript & branch safely without touching your working tree",
    )
    p_inspect.add_argument("session_id", help="Cloud session ID (session_...)")
    p_inspect.add_argument("--timeout", type=float, default=25.0)
    p_inspect.add_argument("--raw", action="store_true", help="Include cleaned raw screen-reader output")
    p_inspect.set_defaults(func=cmd_inspect)

    p_wait = sub.add_parser(
        "wait",
        help="Wait until one or more cloud sessions finish their current turn and print transcripts",
    )
    p_wait.add_argument("session_ids", nargs="+", help="One or more cloud session IDs (session_...)")
    p_wait.add_argument(
        "--min-claude-turns",
        type=int,
        default=None,
        help="Wait until at least N claude responses exist",
    )
    p_wait.add_argument(
        "--until-regex",
        default=None,
        help="Wait until the latest claude message matches this regex (best for multi-tool coding tasks)",
    )
    p_wait.add_argument(
        "--settle-polls",
        type=int,
        default=0,
        help="Require N consecutive unchanged polls after readiness before returning",
    )
    p_wait.add_argument("--interval", type=float, default=15.0, help="Seconds between checks")
    p_wait.add_argument("--timeout", type=float, default=900.0, help="Max total seconds to wait")
    p_wait.add_argument("--inspect-timeout", type=float, default=25.0)
    p_wait.set_defaults(func=cmd_wait)

    p_diff = sub.add_parser(
        "diff",
        help="Inspect remote commits & diff produced by a cloud session without touching your working tree",
    )
    p_diff.add_argument("session_id", help="Cloud session ID (session_...)")
    p_diff.add_argument("--branch", help="Override branch name (skips inspect lookup)")
    p_diff.add_argument("--base", default="main", help="Base branch on origin (default: main)")
    p_diff.add_argument("--patch", action="store_true", help="Include full unified diff")
    p_diff.add_argument("--timeout", type=float, default=25.0)
    p_diff.set_defaults(func=cmd_diff)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
