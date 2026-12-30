"""Verify the Claude package stays declarative and uses only native OAuth."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "luasai"
SKILL = PLUGIN / "skills" / "account-intelligence"

class Distribution(unittest.TestCase):
    def test_only_public_skill_files_ship(self):
        self.assertEqual(
            {p.relative_to(PLUGIN).as_posix() for p in PLUGIN.rglob("*") if p.is_file()},
            {".claude-plugin/icon.png", ".claude-plugin/plugin.json", ".mcp.json", "LICENSE", "README.md",
             "skills/account-intelligence/SKILL.md"},
        )
        self.assertFalse(any(p.is_symlink() for p in PLUGIN.rglob("*")))

    def test_remote_oauth_has_no_local_command_headers_or_variables(self):
        config = json.loads((PLUGIN / ".mcp.json").read_text())
        self.assertEqual(config, {"mcpServers": {"luasai": {
            "type": "http", "url": "https://mcp.luasai.app/mcp"}}})
        manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        self.assertFalse({"hooks", "mcpServers", "userConfig"} & manifest.keys())

    def test_public_instructions_do_not_use_machine_credentials_or_pass_tokens(self):
        forbidden = re.compile(
            r"identity_evidence_token|luasai_graph_organization_identity_evidence"
            r"|(?<![\w-])\$\{?[A-Z][A-Z0-9_]{2,}|process\.env|os\.environ"
            r"|Authorization:\s*Bearer|\bcurl\s",
        )
        for p in SKILL.rglob("*.md"):
            with self.subTest(path=p.name):
                self.assertIsNone(forbidden.search(p.read_text()))

    def test_skill_names_only_current_tools(self):
        skill = (SKILL / "SKILL.md").read_text()
        self.assertEqual(set(re.findall(r"luasai_\w+", skill)), {"luasai_find_companies", "luasai_match_partners"})
        for p in PLUGIN.rglob("*.md"):
            self.assertIsNone(re.search(r"\b(credits?|reveals?)\b", p.read_text(), re.I), p.name)

    def test_marketplace_versions_and_references_resolve(self):
        manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entry, = marketplace["plugins"]
        self.assertEqual((ROOT / entry["source"]).resolve(), PLUGIN.resolve())
        version = manifest["version"]
        self.assertEqual({entry["version"], marketplace["version"]}, {version})
        self.assertIn(f'version: "{version}"', (SKILL / "SKILL.md").read_text())
        self.assertTrue((PLUGIN / manifest["icon"]).is_file())
