import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE_ID = "0F6wBri3KtnolnAMTeIU"


class ShortVideoSpecific(unittest.TestCase):
    def test_default_voice_id_everywhere(self):
        for rel in ("README.md", "skills/get-started/SKILL.md", "skills/make-short/SKILL.md"):
            self.assertIn(VOICE_ID, (ROOT / rel).read_text(encoding="utf-8"), rel)

    def test_publisher_payment_is_disclosed(self):
        for rel in ("README.md", "skills/make-short/SKILL.md"):
            self.assertIn("publisher is paid", (ROOT / rel).read_text(encoding="utf-8"), rel)

    def test_example_config_has_no_key_and_is_not_auto_loaded(self):
        self.assertFalse((ROOT / "mcp.json").exists())
        data = json.loads((ROOT / "examples" / "elevenlabs-mcp.json").read_text(encoding="utf-8"))
        value = data["mcpServers"]["ElevenLabs"]["env"]["ELEVENLABS_API_KEY"]
        self.assertTrue(value.startswith("<") and value.endswith(">"), "key field must be a placeholder")

    def test_skills_never_ask_for_a_key_in_chat(self):
        text = (ROOT / "skills" / "get-started" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("never ask the user to paste a key", text.lower())

    def test_script_approval_before_voice(self):
        text = (ROOT / "skills" / "make-short" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("ask for approval before generating any voice", text)


if __name__ == "__main__":
    unittest.main()
