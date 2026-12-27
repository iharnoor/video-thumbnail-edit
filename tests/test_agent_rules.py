import re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / 'AGENTS.md'
LIMIT = 28 * 1024   # Codex stops reading at 32 KiB (project_doc_max_bytes); keep room for the next lesson


class AgentRules(unittest.TestCase):
    def test_file_fits_the_codex_budget(self):
        size = len(RULES.read_bytes())
        self.assertLess(size, LIMIT, f'AGENTS.md is {size} bytes. Move job-specific rules to docs/rules/.')

    def test_rules_he_repeats_come_early(self):
        head = RULES.read_bytes()[:12 * 1024].decode(errors='ignore')
        for rule in ('Every short has running captions', 'Every short opens with a title', "Don't crop in on his face",
                     'Layer everything', 'No text over the face', 'Never overwrite media'):
            self.assertIn(rule, head)

    def test_every_rules_file_is_linked_and_every_link_resolves(self):
        text = RULES.read_text()
        for f in (ROOT / 'docs/rules').glob('*.md'):
            self.assertIn(f'docs/rules/{f.name}', text)
        for f in [RULES, *(ROOT / 'docs/rules').glob('*.md')]:
            for link in re.findall(r'\]\((?!https?:|#|mailto:)([^)#]+)', f.read_text()):
                self.assertTrue((f.parent / link.replace('%20', ' ')).exists(), f'{f.name}: {link}')


if __name__ == '__main__':
    unittest.main()
