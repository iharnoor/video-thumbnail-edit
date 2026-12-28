import os, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / 'AGENTS.md'
LINK = re.compile(r'\]\((?!https?:|mailto:)([^)#\s]*)(?:#([^)\s]+))?\)')
LIMIT = 24_000   # Antigravity cuts rule files and SKILL.md here; Codex stops reading AGENTS.md at 32 KiB


def anchors(path):
    """GitHub's heading anchors for a Markdown file, plus explicit id="..." anchors."""
    text = re.sub(r'(?ms)^```.*?^```', '', path.read_text())
    found, seen = set(re.findall(r'(?:id|name)="([^"]+)"', text)), {}
    for h in re.findall(r'(?m)^#{1,6} +(.+?) *#*$', text):
        h = re.sub(r'<[^>]+>', '', re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', h)).strip().lower()
        slug = re.sub(r'[^\w\- ]', '', h).replace(' ', '-')
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        found.add(f'{slug}-{n}' if n else slug)
    return found


def broken_links(files):
    bad = []
    for f in files:
        for link, anchor in LINK.findall(f.read_text()):
            target = f.parent / link.replace('%20', ' ') if link else f
            if not target.exists() or (anchor and target.suffix == '.md' and anchor not in anchors(target)):
                bad.append(f'{f.relative_to(ROOT)}: {link}#{anchor}' if anchor else f'{f.relative_to(ROOT)}: {link}')
    return bad


class AgentRules(unittest.TestCase):
    def test_rule_files_are_not_cut_short(self):
        for f in (RULES, *(ROOT / 'docs/rules').glob('*.md')):
            size = len(f.read_bytes())
            self.assertLess(size, LIMIT, f'{f.name} is {size} bytes. Move job-specific rules to another docs/rules/ file.')
        self.assertIn('24,000 bytes', RULES.read_text())

    def test_rules_he_repeats_come_early(self):
        head = RULES.read_bytes()[:12 * 1024].decode(errors='ignore')
        for rule in ('Every short has running captions', 'Every short opens with a title', "Don't crop in on his face",
                     'Layer everything', 'No text over the face', 'Never overwrite media'):
            self.assertIn(rule, head)

    def test_every_rules_file_is_linked_and_every_link_resolves(self):
        text = RULES.read_text()
        for f in (ROOT / 'docs/rules').glob('*.md'):
            self.assertIn(f'docs/rules/{f.name}', text)
        self.assertEqual(broken_links([ROOT / 'README.md', RULES, *(ROOT / 'docs/rules').glob('*.md')]), [])


class Skills(unittest.TestCase):
    """Codex and Claude shorten long skill lists, so descriptions stay short."""

    def setUp(self):
        self.skills = {p.parent.name: p.read_text() for p in (ROOT / '.claude/skills').glob('*/SKILL.md')}

    def test_every_tool_finds_the_same_skills(self):
        self.assertEqual(os.readlink(ROOT / '.agents/skills'), '../.claude/skills')   # relative, so it works in every clone

    def test_skill_files_are_not_cut_short(self):
        for name, text in self.skills.items():
            self.assertLess(len(text.encode()), LIMIT, f'{name}: move detail to its references/ folder')

    def test_descriptions_are_short_and_say_when(self):
        for name, text in self.skills.items():
            front = text.split('---')[1]
            self.assertRegex(front, rf'(?m)^name: {re.escape(name)}$')
            line = re.search(r'(?m)^description: (.*)$', front).group(1)
            self.assertLess(len(line), 500, f'{name}: keep the description to when to use it')
            self.assertRegex(line, r'\bUse (only )?(when|for)\b', name)
            if line[0] not in '\'"':
                self.assertNotRegex(line, r': | #', f'{name}: quote the description or the YAML breaks')

    def routing_rows(self):
        table = RULES.read_text().split('## Which skill to load', 1)[1].split('\n## ', 1)[0]
        return [line for line in table.splitlines() if line.startswith('|')]

    def test_every_skill_is_in_the_routing_table(self):
        listed = set(re.findall(r'`([a-z0-9-]+)`', '\n'.join(self.routing_rows())))
        # /detailed is a quality pass on top of any style, so it sits in the "When | Read" table instead.
        self.assertIn('.claude/skills/detailed/SKILL.md', RULES.read_text())
        self.assertEqual(set(self.skills) - {'detailed'} - listed, set())

    def test_phrases_in_descriptions_are_in_the_routing_table(self):
        """Tools that don't list skills only see the table, so it needs the same quoted phrases."""
        rows, missing = self.routing_rows(), []
        for name, text in self.skills.items():
            row = ' '.join(r for r in rows if f'`{name}`' in r).lower().replace('-', ' ').replace(f'`{name}`'.replace('-', ' '), '')
            when = re.search(r'(?m)^description: (.*)$', text).group(1).split('. ')[0]   # first sentence: the triggers
            missing += [f'{name}: {q}' for q in re.findall(r'"([^"]+)"', when.replace("''", "'"))
                        if name != 'detailed' and not re.search(   # whole words: "doodle" is not in "anidoodle"
                            rf"(?<!\w){re.escape(re.sub(r'^the | (style|look)$', '', q.lower().replace('-', ' ')))}(?!\w)", row)]
        self.assertEqual(missing, [])

    def test_plain_triggers_are_in_the_description_and_the_table(self):
        """The quoted-phrase check can't see triggers written without quotes, so list those here."""
        rows, missing = self.routing_rows(), []
        for name, words in {
            'fast-rpn': ['quick RPN', 'fast RPN', 'fast reel'],
            'match-cut-intro': ['match cut', 'match intro', 'image burst'],
            'premium-paper-cards': ['torn paper', 'paper cards'],
            'podcast-clips': ['podcast', 'interview', 'two-person'],
            'golden-vlog-style': ['vlog', 'trip', 'party'],
            'avatar-video': ['avatar', 'digital twin', 'talking-head'],
            'telepathy-style': ['Telepathy', 'Telepath UI', 'gesture-driven'],
            'huashu-art-motion-style': ['Huashu', 'the art history style'],
            'witteveen-style': ['Midnight Board', 'the dark board'],
        }.items():
            row = ' '.join(r for r in rows if f'`{name}`' in r).replace(f'`{name}`', '')
            line = re.search(r'(?m)^description: (.*)$', self.skills[name]).group(1)
            missing += [f'{name}: {w} ({where})' for w in words for where, text in (('table', row), ('description', line))
                        if not re.search(rf'(?<!\w){re.escape(w.lower())}(?!\w)', text.lower())]
        self.assertEqual(missing, [])

    def test_thinking_orbs_are_reachable_from_the_script(self):
        """The orb rule depends on what the script says, so the entry point has to name those words."""
        row = next(r for r in RULES.read_text().splitlines() if r.startswith('|') and 'Thinking Orbs' in r)
        for word in ('thinking', 'searching', 'connecting', 'building', 'docs/rules/styles.md'):
            self.assertIn(word, row)

    def test_skills_point_to_where_the_outside_styles_rule_lives(self):
        for name, text in self.skills.items():
            self.assertNotIn('outside-styles step in AGENTS.md', text, name)

    def test_links_in_skills_resolve(self):
        self.assertEqual(broken_links((ROOT / '.claude/skills').glob('*/**/*.md')), [])


if __name__ == '__main__':
    unittest.main()
