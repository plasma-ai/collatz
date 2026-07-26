"""Test the math wiki's ledger hook through the real ``wiki`` CLI.

The repository ships ``math/.wiki/wiki.py`` -- a ``Wiki`` subclass
whose ``update()`` regenerates the ledger before the normal sweep.
The suite copies that very hook file into a scratch math wiki and
drives the installed ``wiki`` console script against it, with the
trust store redirected to a scratch config home so nothing
machine-global is touched.
"""

from __future__ import annotations

import os
import pathlib

import pytest

from .._helpers import write_claim
from .conftest import run_wiki

__all__ = [
    'test_hook_regenerates_the_ledger_around_the_sweep',
]

#: the repository's real hook file, relative to the tools package dir
_HOOK_PATH = pathlib.Path(__file__).parents[3] / 'math' / '.wiki' / 'wiki.py'


def test_hook_regenerates_the_ledger_around_the_sweep(
    tmp_path: pathlib.Path,
) -> None:
    """Test the hook lifecycle: refuse untrusted, regenerate, report dry runs."""
    if not _HOOK_PATH.is_file():
        pytest.skip('repository hook file math/.wiki/wiki.py is not present')
    # build a scratch math wiki carrying the repository's real hook
    math_root = tmp_path / 'math'
    control = math_root / '.wiki'
    control.mkdir(parents=True)
    (control / 'settings.json').write_text('{}\n', encoding='utf-8')
    (control / 'wiki.py').write_text(
        _HOOK_PATH.read_text(encoding='utf-8'), encoding='utf-8'
    )
    (math_root / '_index.md').write_text(
        '---\nname: math\ndesc: The mathematics.\ntags: []\nsources: []\n---\n'
        '\n# math\n\n***\n',
        encoding='utf-8',
    )
    write_claim(math_root, 'wall', 1, 'first')
    # redirect the trust store so the test never touches ~/.wiki
    env = dict(os.environ)
    env['WIKI_CONFIG_DIR'] = f'{tmp_path / "confighome"}'
    # an untrusted hook is refused loudly, never silently ignored
    result = run_wiki(tmp_path, 'update', '--path', 'math', env=env)
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert 'untrusted wiki hook' in result.stderr
    # trusting the root unlocks the hook
    result = run_wiki(tmp_path, 'trust', '--path', 'math', env=env)
    assert result.returncode == 0, result.stderr
    # the sweep regenerates the ledger and adopts it into the wiki
    result = run_wiki(tmp_path, 'update', '--path', 'math', env=env)
    assert result.returncode == 0, (result.stdout, result.stderr)
    ledger = math_root / 'lemmas.md'
    content = ledger.read_text(encoding='utf-8')
    assert '| L1 |' in content
    # the sweep stamped the generated frontmatter with tool-owned fields
    assert 'created: ' in content
    # a dry run reports a stale ledger without writing it (check mode
    # exits 1 while changes are pending)
    write_claim(math_root, 'wall', 2, 'second')
    result = run_wiki(tmp_path, 'update', '--path', 'math', '--check', env=env)
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert 'Would update: lemmas.md' in result.stdout
    content = ledger.read_text(encoding='utf-8')
    assert '| L2 |' not in content
    # the writing run converges: the ledger gains the row and keeps stamps
    result = run_wiki(tmp_path, 'update', '--path', 'math', env=env)
    assert result.returncode == 0, (result.stdout, result.stderr)
    content = ledger.read_text(encoding='utf-8')
    assert '| L2 |' in content
    assert 'created: ' in content
    # a second sweep leaves the ledger byte-identical (convergence)
    before = content
    result = run_wiki(tmp_path, 'update', '--path', 'math', env=env)
    assert result.returncode == 0, (result.stdout, result.stderr)
    after = ledger.read_text(encoding='utf-8')
    assert after == before
