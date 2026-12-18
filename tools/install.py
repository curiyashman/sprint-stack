#!/usr/bin/env python3
"""Install the lean tool-building skills once at user scope (all projects).

  python tools/install.py                  -> ~/.cursor/skills/
  python tools/install.py --claude         also ~/.claude/skills/
  python tools/install.py --plugin-local   also symlink into ~/.cursor/plugins/local/sprint-stack
  python tools/install.py --dry-run

Each tool keeps its own docs/lean/ in its own repository; nothing is installed there.
The skill names all start with `lean-`, so they sit beside the PDLC skills without clashing.
"""
import argparse
import os
import shutil
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN_NAME = "sprint-stack"


def main():
    p = argparse.ArgumentParser(description="Install the lean tool-building skills at user scope.")
    p.add_argument("--claude", action="store_true", help="also install into ~/.claude/skills/")
    p.add_argument("--plugin-local", action="store_true", help="symlink this folder to ~/.cursor/plugins/local/sprint-stack")
    p.add_argument("--dry-run", action="store_true", help="print actions without writing")
    args = p.parse_args()

    src_root = os.path.join(REPO, "skills")
    names = sorted(n for n in os.listdir(src_root) if os.path.isfile(os.path.join(src_root, n, "SKILL.md"))) \
        if os.path.isdir(src_root) else []
    if not names:
        print("No skills found. Run: python source/build.py", file=sys.stderr)
        return 1
    dests = [os.path.expanduser("~/.cursor/skills")]
    if args.claude:
        dests.append(os.path.expanduser("~/.claude/skills"))
    for dest_root in dests:
        print(f"-> {dest_root}")
        for name in names:
            dest = os.path.join(dest_root, name)
            if args.dry_run:
                print(f"  would install {name}")
                continue
            os.makedirs(dest_root, exist_ok=True)
            if os.path.isdir(dest):
                shutil.rmtree(dest)
            shutil.copytree(os.path.join(src_root, name), dest, ignore=shutil.ignore_patterns("__pycache__"))
            print(f"  installed {name}")
    if args.plugin_local:
        local = os.path.expanduser("~/.cursor/plugins/local")
        dest = os.path.join(local, PLUGIN_NAME)
        print(f"-> plugin local {dest}")
        if not args.dry_run:
            os.makedirs(local, exist_ok=True)
            if os.path.islink(dest) or os.path.isfile(dest):
                os.remove(dest)
            elif os.path.isdir(dest):
                shutil.rmtree(dest)
            os.symlink(REPO, dest)
            print("  linked. Reload the editor window to pick up the plugin.")
    if not args.dry_run:
        print("Done. Open a tool's folder and ask 'what next' (lean-next) or start with lean-01-ideate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
