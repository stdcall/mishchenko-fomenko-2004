"""Compile the shared styles and inspect the actual numbered records."""
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Numbering(unittest.TestCase):
    def test_book_scheme(self):
        # The sections count through both parts; the problems restart in
        # every section and print «§.n»; the figures count through the book;
        # an answer carries the number of its problem. A reference prints the
        # own number of its target.
        source = '''#import "/content/book-style.typ": book-style, answer-style
#import "/content/main-defs.typ": *
#import "/content/statements.typ": *
#show: book-style
#part() <ch:part-1>
#section[Первый] <sec:first>
#problem[Задача.] <pr:first>
#problem[Задача.] <pr:second>
#fig(rect(width: 1cm, height: 1cm)) <fig:first>
#section[Второй] <sec:second>
#problem[Задача.] <pr:third>
#fig(rect(width: 1cm, height: 1cm)) <fig:second>
#part() <ch:part-2>
#section[Третий] <sec:third>
#problem[Задача.] <pr:fourth>
Ссылки: @pr:second, @pr:third, @pr:fourth, §~@sec:third, рис.~@fig:second.
#answers[Ответы и решения]
#[
  #show: answer-style
  #answers-part(1)
  #answers-section(<sec:first>)
  #answer[@pr:second][Ответ.] <ans:second>
  #fig(rect(width: 1cm, height: 1cm)) <fig:third>
  #answers-section(<sec:third>)
  #answer[@pr:fourth][Ответ.] <ans:fourth>
]
'''
        result = subprocess.run([
            'typst', 'eval', '--root', str(ROOT),
            '--font-path', str(ROOT / 'assets/fonts'),
            '--ignore-system-fonts',
            'query(metadata).map(it => it.value)',
            '--in', '-', '--format', 'json',
        ], input=source, capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        records = json.loads(result.stdout)
        numbered = [(r['family'], r['number']) for r in records
                    if isinstance(r, dict) and r.get('kind') == 'numbered']

        def of(family):
            return [n for f, n in numbered if f == family]

        self.assertEqual(of('pr'), [[1, 1], [1, 2], [2, 1], [3, 1]])
        self.assertEqual(of('fig'), [[1], [2], [3]])
        self.assertEqual(of('ans'), [[1, 2], [3, 1]])
        def headings(level):
            return [r['number'] for r in records if isinstance(r, dict)
                    and r.get('kind') == 'numbered'
                    and r['family'] == 'heading' and r['level'] == level]

        self.assertEqual(headings(1), [[1], [2]])
        self.assertEqual(headings(2), [[1], [2], [3]])
        refs = [r for r in records if isinstance(r, dict)
                and r.get('kind') == 'cross-reference']
        self.assertEqual([r['printed'] for r in refs][:5],
                         ['1.2', '2.1', '3.1', '3', '2'])
        self.assertTrue(all(r['resolved'] for r in refs))


if __name__ == '__main__':
    unittest.main()
