#!/usr/bin/env python3
"""Bookkeeping for the lean tool-building skills. Python 3, standard library only.

  python lean.py check  --root docs/lean           consistency checks (exit 1 on errors)
  python lean.py status --root docs/lean [--write] module table; --write refreshes the roadmap block
  python lean.py next   --root docs/lean           the next step(s)

Reads: 01-idea.md, 02-roadmap.md (module table in section 3), modules/M<nn>-<slug>.md,
deploy.md, security-audit.md. Writes only the block between the lean:status markers
in 02-roadmap.md, and only with `status --write`.
"""
import argparse
import os
import re
import sys

IDEA, ROADMAP, DEPLOY, AUDIT = "01-idea.md", "02-roadmap.md", "deploy.md", "security-audit.md"
MODULE_STATUSES = ("draft", "approved", "building", "built")
FILE_STATUSES = ("draft", "approved")
VERDICTS = ("pending", "pass", "accepted-risk", "fail")
RANK = {"planned": 0, "draft": 1, "approved": 2, "building": 3, "built": 4}
START, END = "<!-- lean:status:start -->", "<!-- lean:status:end -->"
LATER = 99


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def front_matter(text):
    """Flat `key: value` front matter. Lists are written inline: [a, b]."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        line = line.split(" #", 1)[0].rstrip()
        if ":" not in line or line.startswith(" "):
            continue
        k, v = line.split(":", 1)
        v = v.strip().strip("\"'")
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
        out[k.strip()] = v
    return out


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def section(text, pattern):
    """Body of the first `## ` section whose heading matches pattern."""
    m = re.search(r"^## [^\n]*(?:%s)[^\n]*\n(.*?)(?=^## |\Z)" % pattern, text, re.S | re.M | re.I)
    return m.group(1) if m else ""


def ids(value):
    return re.findall(r"M\d{2}", value if isinstance(value, str) else ",".join(value or []))


class Module:
    def __init__(self, mid, name, kind, needed, deps, release, line):
        self.id, self.name, self.kind, self.needed = mid, name, kind, needed
        self.deps, self.release, self.line = deps, release, line
        self.path = self.fm = None
        self.text = ""
        self.status = "planned"
        self.level = 0

    @property
    def open_items(self):
        return re.findall(r"^\s*- \[ \] (.+)$", section(self.text, "Open items"), re.M)

    @property
    def blocking(self):
        return [o for o in self.open_items if "**blocking**" in o.lower()]

    @property
    def rules_without_check(self):
        bad = []
        for line in section(self.text, r"\bRules\b").splitlines():
            c = cells(line)
            if len(c) >= 2 and re.fullmatch(r"R\d+", c[0]) and (len(c) < 3 or not c[-1]):
                bad.append(c[0])
        return bad


class Docs:
    def __init__(self, root):
        self.root = root
        self.errors, self.warnings = [], []
        self.modules, self.order = {}, []
        self.idea = self._fm(IDEA)
        self.roadmap = self._fm(ROADMAP)
        self.deploy = self._fm(DEPLOY)
        self.audit = self._fm(AUDIT)
        if self.roadmap is not None:
            self._table(read(os.path.join(root, ROADMAP)))
        self._files()
        self._levels()

    def _fm(self, name):
        p = os.path.join(self.root, name)
        if not os.path.isfile(p):
            return None
        fm = front_matter(read(p))
        if fm is None:
            self.errors.append(f"{name}: no front matter header")
            return {}
        if name in (IDEA, ROADMAP, DEPLOY, AUDIT) and fm.get("status") not in FILE_STATUSES:
            self.errors.append(f"{name}: status must be one of {', '.join(FILE_STATUSES)}")
        return fm

    def _table(self, text):
        if START in text and END in text:  # the generated status block is not the module table
            text = text[:text.index(START)] + text[text.index(END):]
        head = None
        for line in text.splitlines():
            if not line.lstrip().startswith("|"):
                head = None if head and not line.strip() else head
                continue
            c = cells(line)
            low = [x.lower() for x in c]
            if "id" in low and "module" in low and "depends on" in low:
                head = low
                continue
            if head and re.fullmatch(r"M\d{2}", c[0]) and len(c) >= len(head):
                row = dict(zip(head, c))
                rel = re.search(r"\d+", row.get("release", "1") or "1")
                m = Module(c[0], row.get("module", ""), row.get("kind", "app").lower(),
                           row.get("needed", "yes").lower().startswith("y"),
                           ids(row.get("depends on", "")), int(rel.group()) if rel else LATER, line)
                if m.id in self.modules:
                    self.errors.append(f"{ROADMAP}: {m.id} is listed twice")
                    continue
                self.modules[m.id] = m
                self.order.append(m.id)
        if not self.modules:
            self.errors.append(f"{ROADMAP}: no module table found (needs ID, Module, Depends on columns)")

    def _files(self):
        d = os.path.join(self.root, "modules")
        for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            m = re.match(r"(M\d{2})-.+\.md$", fn)
            rel = f"modules/{fn}"
            if not m:
                if fn.endswith(".md"):
                    self.warnings.append(f"{rel}: name should be M<nn>-<slug>.md")
                continue
            text = read(os.path.join(d, fn))
            fm = front_matter(text)
            if fm is None:
                self.errors.append(f"{rel}: no front matter header")
                continue
            mod = self.modules.get(m.group(1))
            if fm.get("id") != m.group(1):
                self.errors.append(f"{rel}: header id {fm.get('id')!r} does not match the file name")
            if mod is None:
                self.errors.append(f"{rel}: {m.group(1)} is not in the roadmap's module table")
                continue
            if mod.path:
                self.errors.append(f"{rel}: second file for {mod.id} (also {mod.path})")
                continue
            mod.path, mod.fm, mod.text = rel, fm, text
            st = fm.get("status")
            if st not in MODULE_STATUSES:
                self.errors.append(f"{rel}: status must be one of {', '.join(MODULE_STATUSES)}")
            else:
                mod.status = st
            for key in ("lean", "title", "kind", "updated"):
                if not fm.get(key):
                    self.errors.append(f"{rel}: header is missing `{key}`")
            if sorted(ids(fm.get("depends_on", []))) != sorted(mod.deps):
                self.warnings.append(f"{rel}: depends_on differs from the roadmap row ({', '.join(mod.deps) or '-'})")

    def _levels(self):
        state = {}

        def visit(mid, trail):
            if state.get(mid) == 2:
                return self.modules[mid].level
            if state.get(mid) == 1:
                cyc = " -> ".join(trail[trail.index(mid):] + [mid])
                if not any(cyc in e for e in self.errors):
                    self.errors.append(f"{ROADMAP}: dependency cycle {cyc}")
                return 0
            state[mid] = 1
            lvl = 0
            for d in self.modules[mid].deps:
                if d in self.modules:
                    lvl = max(lvl, visit(d, trail + [mid]) + 1)
            self.modules[mid].level = lvl
            state[mid] = 2
            return lvl

        for mid in self.order:
            visit(mid, [])

    # ---- views -------------------------------------------------------------
    @property
    def needed(self):
        return sorted((m for m in self.modules.values() if m.needed), key=lambda m: (m.release, m.level, m.id))

    @property
    def released(self):
        return [int(x) for x in (self.deploy or {}).get("released", []) if str(x).isdigit()]

    @property
    def current_release(self):
        left = sorted({m.release for m in self.needed if m.release not in self.released})
        return left[0] if left else None

    def deps_at(self, m, status):
        return all(RANK[self.modules[d].status] >= RANK[status] for d in m.deps if d in self.modules)


def run_check(docs):
    e, w = docs.errors, docs.warnings
    if docs.idea is None:
        w.append(f"{IDEA}: missing (run lean-01-ideate)")
    if docs.roadmap is None:
        e.append(f"{ROADMAP}: missing (run lean-02-roadmap)")
        return e, w
    building = []
    for mid in docs.order:
        m = docs.modules[mid]
        for d in m.deps:
            if d not in docs.modules:
                e.append(f"{ROADMAP}: {m.id} depends on {d}, which is not in the table")
            elif m.needed and not docs.modules[d].needed:
                e.append(f"{ROADMAP}: {m.id} depends on {d}, which is marked not needed")
            elif m.needed and docs.modules[d].release > m.release:
                w.append(f"{ROADMAP}: {m.id} (release {m.release}) depends on {d} in a later release")
        if not m.needed:
            if m.path:
                w.append(f"{m.path}: {m.id} is marked not needed in the roadmap but has a file")
            continue
        if not m.path:
            continue
        if RANK[m.status] >= RANK["approved"]:
            for r in m.rules_without_check:
                e.append(f"{m.path}: rule {r} has no check")
            if not docs.deps_at(m, "approved"):
                w.append(f"{m.path}: approved before the modules it depends on are approved")
            if docs.roadmap.get("status") != "approved":
                w.append(f"{m.path}: approved while the roadmap is still draft")
        if RANK[m.status] >= RANK["building"]:
            if not docs.deps_at(m, "built"):
                late = [d for d in m.deps if d in docs.modules and docs.modules[d].status != "built"]
                e.append(f"{m.path}: {m.status} before its dependencies are built ({', '.join(late)})")
            for o in m.blocking:
                e.append(f"{m.path}: {m.status} with a blocking open item: {o[:80]}")
        if m.status == "building":
            building.append(m.id)
        if m.status == "built":
            log = section(m.text, "Build log")
            if "(written by lean-04" in log or len(log.strip()) < 40:
                w.append(f"{m.path}: built but the build log is empty")
    if len(building) > 1:
        w.append(f"more than one module is building: {', '.join(building)}")
    for rel in docs.released:
        late = [m.id for m in docs.needed if m.release == rel and m.status != "built"]
        if late:
            e.append(f"{DEPLOY}: release {rel} is marked released but {', '.join(late)} is not built")
    if docs.audit:
        if docs.audit.get("verdict") not in VERDICTS:
            e.append(f"{AUDIT}: verdict must be one of {', '.join(VERDICTS)}")
        for rel in docs.released:
            if str(docs.audit.get("release")) == str(rel) and docs.audit.get("verdict") in ("pending", "fail"):
                e.append(f"{DEPLOY}: release {rel} is live but its audit verdict is {docs.audit.get('verdict')}")
    return e, w


def run_next(docs):
    if docs.idea is None and docs.roadmap is None:
        return ["lean-01-ideate: no idea file yet"]
    if docs.roadmap is None or not docs.modules:
        return ["lean-02-roadmap: write the roadmap from the idea"]
    out = []
    if docs.roadmap.get("status") != "approved":
        out.append("lean-02-roadmap: the roadmap is still draft; get it approved")
    cur = docs.current_release
    if cur is None:
        return out + ["Every release in the roadmap is live. Add modules with lean-02-roadmap to continue."]
    mods = [m for m in docs.needed if m.release == cur]
    build = [m for m in mods if m.status in ("approved", "building") and docs.deps_at(m, "built") and not m.blocking]
    build.sort(key=lambda m: (m.status != "building", m.level, m.id))
    if build:
        m = build[0]
        verb = "resume" if m.status == "building" else "build"
        out.append(f"lean-04-build: {verb} {m.id} {m.name}")
    spec = [m for m in mods if m.status in ("planned", "draft") and docs.deps_at(m, "approved")]
    found = [m for m in mods if m.status in ("planned", "draft") and m.kind == "foundation"]
    if len(found) > 1:
        out.append("lean-03-module: foundation pass for " + ", ".join(m.id for m in found))
    elif spec:
        m = spec[0]
        out.append(f"lean-03-module: {'finish' if m.status == 'draft' else 'write'} {m.id} {m.name}")
    m00 = docs.modules.get("M00")
    if docs.deploy is None and m00 and m00.status == "built":
        out.append("lean-05-deploy: setup, and put the app on the preview environment")
    if all(m.status == "built" for m in mods):
        a = docs.audit or {}
        if docs.deploy is None:
            pass
        elif str(a.get("release")) != str(cur) or a.get("verdict") in (None, "pending"):
            out.append(f"lean-06-security-audit: audit release {cur} on the preview")
        elif a.get("verdict") == "fail":
            out.append("lean-04-build: fix the open findings, then lean-06-security-audit to retest")
        else:
            out.append(f"lean-05-deploy: release {cur} to production (audit verdict: {a.get('verdict')})")
    if not out or (len(out) == 1 and out[0].startswith("lean-02")):
        blocked = [m for m in mods if m.status != "built"]
        for m in blocked:
            why = f"blocking open item: {m.blocking[0][:60]}" if m.blocking else \
                "waits for " + ", ".join(d for d in m.deps if d in docs.modules and docs.modules[d].status != "built")
            out.append(f"blocked: {m.id} {m.name} ({m.status}; {why})")
    return out


def status_lines(docs):
    L = ["| ID | Module | Kind | Release | Level | Status | Depends on | Open (blocking) |",
         "|---|---|---|---|---|---|---|---|"]
    for mid in docs.order:
        m = docs.modules[mid]
        rel = "later" if m.release == LATER else str(m.release)
        if not m.needed:
            L.append(f"| {m.id} | {m.name} | {m.kind} | - | - | not needed | - | - |")
            continue
        op = f"{len(m.open_items)} ({len(m.blocking)})" if m.path else "-"
        L.append(f"| {m.id} | {m.name} | {m.kind} | {rel} | {m.level} | {m.status} | {', '.join(m.deps) or '-'} | {op} |")
    need = docs.needed
    built = sum(m.status == "built" for m in need)
    a, d = docs.audit, docs.deploy
    L += ["",
          f"Modules built: {built} of {len(need)}. Live releases: {', '.join(map(str, docs.released)) or 'none'}. "
          + (f"Audit: release {a.get('release')}, round {a.get('round')}, verdict {a.get('verdict')}." if a else "Audit: not run.")
          + ("" if d is not None else " Deploy: not set up."),
          "", "**Next**"]
    L += [f"- {n}" for n in run_next(docs)]
    return L


def write_status(docs, lines):
    p = os.path.join(docs.root, ROADMAP)
    text = read(p)
    if START not in text or END not in text:
        return False
    a, b = text.index(START) + len(START), text.index(END)
    new = text[:a] + "\n" + "\n".join(lines) + "\n" + text[b:]
    if new != text:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new)
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lean tool-building bookkeeping")
    ap.add_argument("command", choices=("check", "status", "next"))
    ap.add_argument("--root", default="docs/lean", help="the docs path (default: docs/lean)")
    ap.add_argument("--write", action="store_true", help="status: rewrite the status block in the roadmap")
    args = ap.parse_args(argv)
    if not os.path.isdir(args.root):
        print(f"No docs at {args.root}. Start with lean-01-ideate.")
        return 0 if args.command == "next" else 1
    docs = Docs(args.root)
    if args.command == "check":
        errors, warnings = run_check(docs)
        for m in errors:
            print("ERROR  ", m)
        for m in warnings:
            print("WARNING", m)
        print(f"{len(errors)} errors, {len(warnings)} warnings")
        return 1 if errors else 0
    if args.command == "next":
        print("\n".join(run_next(docs)))
        return 0
    if docs.roadmap is None or not docs.modules:
        print("\n".join(run_next(docs)))
        return 0
    lines = status_lines(docs)
    print("\n".join(lines))
    if args.write and not write_status(docs, lines):
        print(f"\nNot written: {ROADMAP} has no {START} / {END} markers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
