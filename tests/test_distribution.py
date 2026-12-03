"""Verify the Claude package stays declarative and uses only native OAuth."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "luasai"
SKILL = PLUGIN / "skills" / "account-intelligence"
REFERENCES = SKILL / "references"

class Distribution(unittest.TestCase):
    def test_only_public_skill_files_ship(self):
        self.assertEqual(
            {p.relative_to(PLUGIN).as_posix() for p in PLUGIN.rglob("*") if p.is_file()},
            {".claude-plugin/plugin.json", ".mcp.json", "assets/luasai.png",
             "skills/account-intelligence/SKILL.md",
             "skills/account-intelligence/references/bounded-account-list-workflow.md",
             "skills/account-intelligence/references/relationship-writeback-stage.md"},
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
        router = (SKILL / "SKILL.md").read_text()
        self.assertIn("own OAuth", router)
        self.assertIn("reconnect in Claude", router)

    def test_account_match_and_requested_partner_workflows_remain(self):
        router = (SKILL / "SKILL.md").read_text()
        for name in ("luasai_graph_recommend_accounts", "luasai_graph_prepare_organization_choices"):
            self.assertIn(name, router)
        bounded = (REFERENCES / "bounded-account-list-workflow.md").read_text()
        self.assertIn("luasai_graph_organization_candidates", bounded)
        self.assertIn("execution-incomplete", router)
        workflow = (REFERENCES / "relationship-writeback-stage.md").read_text()
        for name in ("luasai_graph_search", "luasai_graph_reveal", "account_input_refs"):
            self.assertIn(name, workflow)
        self.assertIn("approval flow", workflow)

    def test_marketplace_versions_and_references_resolve(self):
        manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entry, = marketplace["plugins"]
        self.assertEqual((ROOT / entry["source"]).resolve(), PLUGIN.resolve())
        version = manifest["version"]
        self.assertEqual({entry["version"], marketplace["version"]}, {version})
        self.assertIn(f'version: "{version}"', (SKILL / "SKILL.md").read_text())
        self.assertTrue((PLUGIN / manifest["icon"]).is_file())
        for p in SKILL.rglob("*.md"):
            for name in re.findall(r'`([a-z][a-z0-9/-]+\.md)`|\]\(([a-z][a-z0-9/-]+\.md)\)', p.read_text()):
                name = next(n for n in name if n)
                self.assertTrue((p.parent / name).is_file() or
                    (REFERENCES / name).is_file() or (SKILL / name).is_file(),
                    f"{p.name}: {name}")
