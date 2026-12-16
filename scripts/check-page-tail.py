"""Refuse a commit that ships a truncated page.

The religious page once went out written as head + sections with the tail
forgotten: no </main>, no </body>, no </html>, and no player script. The page
looked fine and every play button was dead. This check reads the file that is
about to be committed, not the one in memory.
"""
import subprocess
import sys
from pathlib import Path

PAGE = 'religious/index.html'
ROOT = Path(__file__).resolve().parents[1]


def staged_page():
    p = subprocess.run(['git', '-C', str(ROOT), 'show', ':' + PAGE],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout


def main():
    text = staged_page()
    if text is None:
        return 0
    last = text[-100:]
    problems = []
    if '</html>' not in last:
        problems.append('the document does not end with </html> (last 100 bytes: %r)' % last)
    if '<script' not in text[-400:]:
        problems.append('the player script is not at the end of the document')
    if '<section class="ep"' not in text:
        problems.append('the page carries no episode cards')
    if problems:
        print('REFUSING THIS COMMIT: %s is not a complete page' % PAGE, file=sys.stderr)
        for x in problems:
            print('  - ' + x, file=sys.stderr)
        print('  a visitor would see cards and a dead play button', file=sys.stderr)
        return 1
    cards = text.count('<section class="ep"')
    print('page tail ok: %s ends with </html>, player script present, %d cards'
          % (PAGE, cards))
    return 0


if __name__ == '__main__':
    sys.exit(main())
