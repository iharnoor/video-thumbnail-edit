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


class Skills(unittest.TestCase):
    """Limits: Antigravity cuts SKILL.md at 24,000 bytes. Codex and Claude shorten long skill lists."""

    def setUp(self):
        self.skills = {p.parent.name: p.read_text() for p in (ROOT / '.claude/skills').glob('*/SKILL.md')}

    def test_every_tool_finds_the_same_skills(self):
        self.assertEqual((ROOT / '.agents/skills').resolve(), (ROOT / '.claude/skills').resolve())

    def test_skill_files_are_not_cut_short(self):
        for name, text in self.skills.items():
            self.assertLess(len(text.encode()), 24_000, f'{name}: move detail to its references/ folder')

    def test_descriptions_are_short_and_say_when(self):
        for name, text in self.skills.items():
            front = text.split('---')[1]
            self.assertRegex(front, rf'(?m)^name: {re.escape(name)}$')
            line = re.search(r'(?m)^description: (.*)$', front).group(1)
            self.assertLess(len(line), 500, f'{name}: keep the description to when to use it')
            self.assertRegex(line, r'\bUse (only )?(when|for)\b', name)

    def test_every_skill_is_in_the_routing_files(self):
        rules = RULES.read_text()
        for name in self.skills:
            self.assertIn(name, rules, f'add {name} to "Which skill to load" in AGENTS.md')

    def test_links_in_skills_resolve(self):
        for f in (ROOT / '.claude/skills').glob('*/**/*.md'):
            for link in re.findall(r'\]\((?!https?:|#|mailto:)([^)#\s]+)', f.read_text()):
                self.assertTrue((f.parent / link.replace('%20', ' ')).exists(), f'{f.parent.name}/{f.name}: {link}')


if __name__ == '__main__':
    unittest.main()
