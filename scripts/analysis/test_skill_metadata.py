"""Check standard YAML and Agent Skills metadata, including standalone references.

Run with PyYAML installed. The legacy skill intentionally uses repo-relative links.
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
STANDALONE = {"audio-model-evaluation", "audio-production-workflow"}


class SkillMetadataTests(unittest.TestCase):
    def test_all_skill_frontmatter(self):
        files = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(STANDALONE.issubset({p.parent.name for p in files}))
        self.assertIn("audiogen-research", {p.parent.name for p in files})
        for path in files:
            with self.subTest(skill=path.parent.name):
                lines = path.read_text(encoding="utf-8").splitlines()
                self.assertEqual(lines[0], "---")
                end = lines.index("---", 1)
                meta = yaml.safe_load("\n".join(lines[1:end]))
                self.assertIsInstance(meta, dict)
                name = meta["name"]
                description = meta["description"]
                self.assertIsInstance(name, str)
                self.assertLessEqual(len(name), 64)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertEqual(name, path.parent.name)
                self.assertIsInstance(description, str)
                self.assertTrue(1 <= len(description.strip()) <= 1024)
                if "license" in meta:
                    self.assertIsInstance(meta["license"], str)
                    self.assertTrue(meta["license"])
                if name in STANDALONE:
                    self.assertEqual(meta.get("license"), "MIT")
                    self.assertEqual((path.parent / "LICENSE.txt").read_bytes(),
                                     (ROOT / "LICENSES/MIT.txt").read_bytes())

    def test_standalone_relative_links(self):
        for name in STANDALONE:
            folder = (ROOT / "skills" / name).resolve()
            self.assertTrue((folder / "references").is_dir())
            for path in folder.rglob("*.md"):
                for href in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                    if "://" in href:
                        continue
                    with self.subTest(skill=name, path=path.name, href=href):
                        target = (path.parent / href.split("#")[0]).resolve()
                        self.assertTrue(target.is_relative_to(folder))
                        self.assertTrue(target.exists())


if __name__ == "__main__":
    unittest.main()
