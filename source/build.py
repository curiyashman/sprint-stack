#!/usr/bin/env python3
"""Builds the installable skills from source/.

  python source/build.py          write skills/<name>/ for every source/skills/<name>.md
  python source/build.py --check  fail if skills/ differs from source (used by CI)

Each skill folder gets:
  SKILL.md             source/skills/<name>.md with {{CORE}} replaced by source/core.md
  references/<pack>    the packs this skill uses (see PACKS)
  scripts/lean.py      tools/lean.py
"""
import filecmp
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = "skills"
PACKS = {
    "foundation-modules.md": ["lean-02-roadmap", "lean-03-module", "lean-04-build"],
    "security-checklist.md": ["lean-03-module", "lean-04-build", "lean-06-security-audit"],
}


def build(out):
    core = open(os.path.join(HERE, "core.md")).read().strip("\n")
    names, problems = [], []
    root = os.path.join(out, OUT)
    if os.path.isdir(root):
        shutil.rmtree(root)
    for fn in sorted(os.listdir(os.path.join(HERE, "skills"))):
        if not fn.endswith(".md"):
            continue
        name = fn[:-3]
        names.append(name)
        text = open(os.path.join(HERE, "skills", fn)).read()
        if text.count("{{CORE}}") != 1:
            problems.append(f"{name}: needs exactly one {{{{CORE}}}}")
        text = text.replace("{{CORE}}", core)
        m = re.match(r'---\nname: (.+)\ndescription: "(.+)"\n---\n', text)
        if not m or m.group(1) != name:
            problems.append(f"{name}: frontmatter name must match the file name")
        else:
            d = m.group(2)
            if len(d) > 1024:
                problems.append(f"{name}: description is {len(d)} characters (max 1024)")
            if "<" in d or ">" in d:
                problems.append(f"{name}: description contains angle brackets")
        d = os.path.join(root, name)
        os.makedirs(os.path.join(d, "scripts"))
        with open(os.path.join(d, "SKILL.md"), "w") as f:
            f.write(text if text.endswith("\n") else text + "\n")
        shutil.copyfile(os.path.join(REPO, "tools", "lean.py"), os.path.join(d, "scripts", "lean.py"))
        for pack, users in PACKS.items():
            if name in users:
                os.makedirs(os.path.join(d, "references"), exist_ok=True)
                shutil.copyfile(os.path.join(HERE, "packs", pack), os.path.join(d, "references", pack))
            elif f"references/{pack}" in text:
                problems.append(f"{name}: cites references/{pack} but is not in PACKS")
    for name in names:  # every skill named in a SKILL.md must exist
        for ref in re.findall(r"\blean-(?:0\d-[a-z-]+[a-z]|next)\b", open(os.path.join(root, name, "SKILL.md")).read()):
            if ref not in names:
                problems.append(f"{name}: names unknown skill {ref}")
    return names, problems


def tree(root):
    out = {}
    for dp, _, fns in os.walk(os.path.join(root, OUT)):
        for fn in fns:
            p = os.path.join(dp, fn)
            out[os.path.relpath(p, root)] = p
    return out


def main():
    if "--check" in sys.argv:
        tmp = tempfile.mkdtemp()
        names, problems = build(tmp)
        a, b = tree(tmp), tree(REPO)
        for rel in sorted(set(a) | set(b)):
            if "__pycache__" in rel:
                continue
            if rel not in b:
                problems.append(f"missing in repo (run build): {rel}")
            elif rel not in a:
                problems.append(f"not produced by source: {rel}")
            elif not filecmp.cmp(a[rel], b[rel], shallow=False):
                problems.append(f"out of date (run build): {rel}")
        shutil.rmtree(tmp)
    else:
        names, problems = build(REPO)
        for n in names:
            print(f"{n:26} SKILL.md {os.path.getsize(os.path.join(REPO, OUT, n, 'SKILL.md')):6} bytes")
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(names)} skills, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
