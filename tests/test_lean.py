"""Tests for tools/lean.py against the sample tool. Run: python -m unittest discover tests"""
import os, shutil, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import lean  # noqa: E402



def rd(p):
    with open(p) as f:
        return f.read()


SAMPLE = os.path.join(HERE, "..", "examples", "sample-tool", "docs", "lean")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.root = os.path.join(self.tmp, "lean")
        shutil.copytree(SAMPLE, self.root)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, rel, old, new):
        p = os.path.join(self.root, rel)
        t = rd(p)
        self.assertIn(old, t, f"{old!r} not in {rel}")
        with open(p, "w") as f:
            f.write(t.replace(old, new, 1))

    def write(self, rel, text):
        with open(os.path.join(self.root, rel), "w") as f:
            f.write(text)

    def check(self):
        return lean.run_check(lean.Docs(self.root))

    def next(self):
        return lean.run_next(lean.Docs(self.root))

    def set_status(self, rel, old, new):
        self.edit(rel, f"status: {old}", f"status: {new}")


M01, M02 = "modules/M01-design-system.md", "modules/M02-users-and-sign-in.md"


class Sample(Base):
    def test_sample_is_clean(self):
        self.assertEqual(self.check(), ([], []))

    def test_levels_and_status(self):
        d = lean.Docs(self.root)
        self.assertEqual([d.modules[m].level for m in ("M00", "M01", "M03", "M04", "M06")], [0, 1, 2, 3, 4])
        self.assertEqual(d.modules["M03"].status, "planned")
        self.assertFalse(d.modules["M09"].needed)

    def test_next_on_sample(self):
        n = self.next()
        self.assertEqual(n[0], "lean-04-build: build M01 Design system")
        self.assertIn("lean-03-module: foundation pass for M02, M03, M04", n)
        self.assertTrue(any(x.startswith("lean-05-deploy: setup") for x in n))

    def test_status_write_is_idempotent(self):
        d = lean.Docs(self.root)
        self.assertTrue(lean.write_status(d, lean.status_lines(d)))
        first = rd(os.path.join(self.root, lean.ROADMAP))
        self.assertIn("| M06 | Leave requests | app | 1 | 4 | planned | M05 | - |", first)
        d = lean.Docs(self.root)
        lean.write_status(d, lean.status_lines(d))
        self.assertEqual(first, rd(os.path.join(self.root, lean.ROADMAP)))
        self.assertEqual(self.check(), ([], []))


class Checks(Base):
    def test_building_before_dependency_built(self):
        self.edit("modules/M00-architecture.md", "status: built", "status: approved")
        self.set_status(M01, "approved", "building")
        errors, _ = self.check()
        self.assertTrue(any("before its dependencies are built (M00)" in e for e in errors))

    def test_blocking_open_item_stops_build(self):
        self.set_status(M02, "draft", "building")
        errors, _ = self.check()
        self.assertTrue(any("blocking open item" in e for e in errors))

    def test_rule_without_check(self):
        self.edit(M02, "| Given a Google account from another domain, sign-in is refused and no user row is created |", "| |")
        self.assertEqual(self.check()[0], [])  # draft: allowed
        self.set_status(M02, "draft", "approved")
        errors, _ = self.check()
        self.assertTrue(any("rule R1 has no check" in e for e in errors))

    def test_unknown_dependency_and_cycle(self):
        self.edit("02-roadmap.md", "| M05 | Allowances | app | yes | M02, M03 |", "| M05 | Allowances | app | yes | M02, M06, M42 |")
        errors, _ = self.check()
        self.assertTrue(any("M42, which is not in the table" in e for e in errors))
        self.assertTrue(any("dependency cycle" in e for e in errors))

    def test_module_file_not_in_roadmap(self):
        self.write("modules/M33-ghost.md", "---\nlean: module\nid: M33\ntitle: Ghost\nkind: app\ndepends_on: []\nstatus: draft\nupdated: 2026-12-18\n---\n# M33\n")
        errors, _ = self.check()
        self.assertTrue(any("M33 is not in the roadmap" in e for e in errors))

    def test_depends_on_mismatch_warns(self):
        self.edit(M01, "depends_on: [M00]", "depends_on: []")
        _, warnings = self.check()
        self.assertTrue(any("depends_on differs" in w for w in warnings))

    def test_depends_on_not_needed_module(self):
        self.edit("02-roadmap.md", "| M06 | Leave requests | app | yes | M05 |", "| M06 | Leave requests | app | yes | M05, M09 |")
        errors, _ = self.check()
        self.assertTrue(any("M09, which is marked not needed" in e for e in errors))

    def test_built_with_empty_log_warns(self):
        self.set_status(M01, "approved", "built")
        _, warnings = self.check()
        self.assertTrue(any("build log is empty" in w for w in warnings))


class Next(Base):
    def all_built(self, release=1):
        """Give every needed module of the release a built file."""
        d = lean.Docs(self.root)
        for m in d.needed:
            if m.release != release:
                continue
            body = (f"---\nlean: module\nid: {m.id}\ntitle: {m.name}\nkind: {m.kind}\n"
                    f"depends_on: [{', '.join(m.deps)}]\nstatus: built\nupdated: 2026-12-18\n---\n# {m.id}\n\n"
                    "## 10. Build log\n**Built:** 2026-12-18, commit abc1234. Files touched and tests listed here.\n\n## 11. Open items\n")
            if m.path:
                os.remove(os.path.join(self.root, m.path))
            self.write(f"modules/{m.id}-x.md", body)

    def deploy(self, released="[]"):
        self.write("deploy.md", f"---\nlean: deploy\ntitle: Leave Desk\nstatus: approved\nreleased: {released}\nupdated: 2026-12-18\n---\n")

    def audit(self, verdict, release=1):
        self.write("security-audit.md", f"---\nlean: audit\ntitle: Leave Desk\nstatus: approved\nrelease: {release}\nround: 1\nverdict: {verdict}\nupdated: 2026-12-18\n---\n")

    def test_empty_docs(self):
        empty = os.path.join(self.tmp, "empty")
        os.makedirs(empty)
        self.assertEqual(lean.run_next(lean.Docs(empty)), ["lean-01-ideate: no idea file yet"])

    def test_idea_only(self):
        os.remove(os.path.join(self.root, "02-roadmap.md"))
        self.assertTrue(self.next()[0].startswith("lean-02-roadmap"))

    def test_resume_building_first(self):
        self.set_status(M01, "approved", "building")
        self.assertEqual(self.next()[0], "lean-04-build: resume M01 Design system")

    def test_release_path(self):
        self.all_built()
        self.assertEqual(self.check()[0], [])
        self.assertTrue(self.next()[0].startswith("lean-05-deploy: setup"))
        self.deploy()
        self.assertEqual(self.next(), ["lean-06-security-audit: audit release 1 on the preview"])
        self.audit("fail")
        self.assertTrue(self.next()[0].startswith("lean-04-build: fix the open findings"))
        self.audit("pass")
        self.assertEqual(self.next(), ["lean-05-deploy: release 1 to production (audit verdict: pass)"])
        self.deploy("[1]")
        self.assertEqual(self.check()[0], [])
        self.assertEqual(self.next(), ["lean-03-module: write M07 Team calendar"])

    def test_released_with_unbuilt_module_or_failed_audit(self):
        self.deploy("[1]")
        self.assertTrue(any("release 1 is marked released" in e for e in self.check()[0]))
        self.all_built()
        self.audit("fail")
        self.assertTrue(any("audit verdict is fail" in e for e in self.check()[0]))

    def test_blocked_is_explained(self):
        self.set_status("modules/M00-architecture.md", "built", "draft")
        self.edit("modules/M00-architecture.md", "## 11. Open items\n", "## 11. Open items\n- [ ] **Blocking** Which host?\n")
        n = self.next()
        self.assertTrue(any("foundation pass" in x for x in n))


if __name__ == "__main__":
    unittest.main()
