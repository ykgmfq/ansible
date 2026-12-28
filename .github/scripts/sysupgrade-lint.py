#!/usr/bin/env python3
"""Fail if a role writes a router file that a firmware upgrade would wipe."""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
KEEP_LIST = "/etc/sysupgrade.conf"
# OpenWRT preserves /etc/config/ and these files by itself (/lib/upgrade/keep.d).
BUILTIN_KEPT = {"/etc/shadow", "/etc/dropbear/authorized_keys", "/etc/crontabs/root"}
WRITERS = {"template", "copy", "file", "lineinfile", "blockinfile"}


def walk(tasks):
    for task in tasks or []:
        if not isinstance(task, dict):
            continue
        yield task
        for section in ("block", "rescue", "always"):
            yield from walk(task.get(section))


def openwrt_writes(task):
    """Return (module, path, line) when the task is an OpenWRT file writer, else None."""
    for key, args in task.items():
        module = key.removeprefix("community.openwrt.")
        if key != module and module in WRITERS and isinstance(args, dict):
            return module, args.get("dest") or args.get("path"), args.get("line")
    return None


def main() -> int:
    written: dict[str, list[str]] = {}
    kept: set[str] = set()
    for file in sorted(ROOT.glob("roles/*/*/*.yml")):
        if file.parent.name not in {"tasks", "handlers"}:
            continue
        for task in walk(yaml.safe_load(file.read_text())):
            found = openwrt_writes(task)
            if found is None:
                continue
            _, path, line = found
            if path == KEEP_LIST:
                kept.add(line)
            elif path and not path.startswith("/etc/config/"):
                written.setdefault(path, []).append(str(file.relative_to(ROOT)))
    missing = {path: files for path, files in written.items() if path not in kept | BUILTIN_KEPT}
    for path, files in missing.items():
        print(f"{path} (written in {', '.join(sorted(set(files)))}) is not in {KEEP_LIST}", file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
