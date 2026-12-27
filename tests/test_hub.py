"""Tests for AgentSkills hub catalog and cross-platform installer."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install.py"
spec = importlib.util.spec_from_file_location("hub_install", SCRIPT)
inst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inst)


def run(args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = inst.main(args)
    return code, out.getvalue(), err.getvalue()


def make_fake_local_repos(root, items):
    for repo, skill in items:
        sdir = root / repo / "skills" / skill
        sdir.mkdir(parents=True, exist_ok=True)
        (sdir / "SKILL.md").write_text(f"---\nname: {skill}\ndescription: test\n---\n# {repo}\n", encoding="utf-8")


class AgentSkillsHubTests(unittest.TestCase):
    def test_catalog_integrity_and_counts(self):
        cat = inst.load_catalog(ROOT / "catalog.json")
        skills = cat["skills"]
        self.assertEqual(len(skills), 38)
        cat_ids = {c["id"] for c in cat["categories"]}
        self.assertEqual(len(cat_ids), 6)
        repos = set()
        names = set()
        total_tests = 0
        for item in skills:
            self.assertIn(item["category"], cat_ids)
            self.assertNotIn(item["repo"], repos)
            self.assertNotIn(item["skill_name"], names)
            repos.add(item["repo"])
            names.add(item["skill_name"])
            self.assertTrue(item["url"].startswith("https://github.com/liujunnbb-star/"))
            self.assertGreaterEqual(item["tests"], 10)
            self.assertGreaterEqual(len(item["topics"]), 5)
            total_tests += item["tests"]
        self.assertEqual(total_tests, 753)

    def test_list_and_dry_run(self):
        code, out, err = run(["--list"])
        self.assertEqual(code, 0, err)
        for expected in ("blind-check", "table-forge", "grant-check", "env-audit",
                         "consent-diff", "patch-fence", "paper-gate", "prompt-diff", "mcp-audit",
                         "trace-slice", "cost-guard", "release-check", "doc-sync", "config-diff",
                         "docker-audit", "sql-guard", "dataset-diff"):
            self.assertIn(expected, out)

        code, out, err = run(["--category", "agent-engineering", "--dry-run", "--target", "/tmp/demo-target"])
        self.assertEqual(code, 0, err)
        self.assertIn("consent-diff", out)
        self.assertIn("patch-fence", out)
        self.assertIn("mcp-audit", out)

    def test_local_root_install_skip_and_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            repos_dir = base / "repos"
            target_dir = base / "installed"
            make_fake_local_repos(repos_dir, [
                ("BlindCheck", "blind-check"),
                ("TableForge", "table-forge"),
            ])
            code, out, err = run([
                "blind-check", "TableForge",
                "--local-root", str(repos_dir),
                "--target", str(target_dir),
            ])
            self.assertEqual(code, 0, err)
            self.assertTrue((target_dir / "blind-check" / "SKILL.md").is_file())
            self.assertTrue((target_dir / "table-forge" / "SKILL.md").is_file())
            self.assertIn("[installed]", out)

            # Second run without --force skips existing
            code2, out2, _ = run([
                "blind-check",
                "--local-root", str(repos_dir),
                "--target", str(target_dir),
            ])
            self.assertEqual(code2, 0)
            self.assertIn("skipped", out2)

            # With --force overwrites cleanly
            code3, out3, _ = run([
                "blind-check",
                "--local-root", str(repos_dir),
                "--target", str(target_dir),
                "--force",
            ])
            self.assertEqual(code3, 0)
            self.assertIn("[installed]", out3)

    def test_invalid_category_and_skill_return_two(self):
        self.assertEqual(run(["--category", "nonexistent"])[0], 2)
        self.assertEqual(run(["no-such-skill"])[0], 2)
        self.assertEqual(run([])[0], 2)

    def test_readme_mentions_all_34_repos(self):
        cat = inst.load_catalog(ROOT / "catalog.json")
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        for item in cat["skills"]:
            self.assertIn(item["repo"], en)
            self.assertIn(item["repo"], zh)

    def test_static_site_is_deterministic_and_safe(self):
        site_script = ROOT / "scripts" / "build_site.py"
        site_spec = importlib.util.spec_from_file_location("hub_build_site", site_script)
        bs = importlib.util.module_from_spec(site_spec)
        site_spec.loader.exec_module(bs)
        self.assertEqual(bs.main(["--check"]), 0)
        html = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        js = (ROOT / "docs" / "assets" / "site.js").read_text(encoding="utf-8")
        self.assertNotIn("http://", html)
        self.assertIn("ConsentDiff v0.5.1", html)
        self.assertIn("PatchFence v0.3.0", html)
        self.assertIn("PaperGate v0.1.0", html)
        self.assertIn("SkillLint v0.2.0", html)
        self.assertNotIn("innerHTML", js)
        self.assertNotIn("eval(", js)


if __name__ == "__main__":
    unittest.main()
