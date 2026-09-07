"""Test enumeration of the current content before staging."""

from __future__ import annotations

import pathlib
import subprocess

import pytest

from tools.core.files import prospective_tree, repository_files

from .._helpers import run_git

__all__ = [
    'test_files_follow_unstaged_moves_and_ignore_scratch',
    'test_prospective_tree_hashes_entries_the_index_marks_as_unchanged',
    'test_prospective_tree_reads_the_working_tree_and_spares_the_index',
]


def test_files_follow_unstaged_moves_and_ignore_scratch(tmp_path: pathlib.Path) -> None:
    """Deleted sources disappear, new destinations remain, and scratch is ignored."""
    subprocess.run(['git', 'init', '-q'], cwd=tmp_path, check=True)
    original = tmp_path / 'old.md'
    original.write_text('# Old\n', encoding='utf-8')
    subprocess.run(['git', 'add', 'old.md'], cwd=tmp_path, check=True)
    moved = tmp_path / 'new.md'
    original.rename(moved)
    (tmp_path / '.gitignore').write_text('tmp/\n', encoding='utf-8')
    scratch = tmp_path / 'tmp'
    scratch.mkdir()
    (scratch / 'run.md').write_text('# Runtime\n', encoding='utf-8')
    assert repository_files(tmp_path) == [tmp_path / '.gitignore', moved]


def test_prospective_tree_reads_the_working_tree_and_spares_the_index(
    tmp_path: pathlib.Path,
) -> None:
    """The id names the prefix content a commit made now would record.

    A clean checkout fingerprints to the committed subtree, so the id
    is content-addressed and portable; an unstaged edit changes it
    while excluded runtime content never does -- not when the ignore
    rules stop covering it, and not when the real index carries it --
    and that content is never hashed; the real index is never touched;
    a prefix Git cannot write raises with Git's reason; and outside a
    checkout there is no prospective tree.
    """
    # a committed checkout with a lean/ prefix and ignored runtime content
    repo = tmp_path / 'repo'
    lean = repo / 'lean'
    (lean / 'Collatz').mkdir(parents=True)
    (repo / '.gitignore').write_text('.lake/\n', encoding='utf-8')
    source = lean / 'Collatz' / 'Basic.lean'
    source.write_text('theorem t : True := trivial\n', encoding='utf-8')
    runtime = lean / '.lake' / 'build' / 'Basic.olean'
    runtime.parent.mkdir(parents=True)
    runtime.write_text('object\n', encoding='utf-8')
    run_git(repo, 'init', '-q', '-b', 'main')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'seed')
    index = run_git(repo, 'ls-files', '-s').stdout
    # a clean checkout fingerprints to the committed subtree
    committed = run_git(repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    assert prospective_tree(repo, 'lean', exclude=('lean/.lake',)) == committed
    # an unstaged edit changes the id; excluded runtime content never does
    source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
    edited = prospective_tree(repo, 'lean', exclude=('lean/.lake',))
    assert edited != committed
    runtime.write_text('rebuilt\n', encoding='utf-8')
    assert prospective_tree(repo, 'lean', exclude=('lean/.lake',)) == edited
    # nor does excluded content the ignore rules stop covering: it stays
    # out of the copy, and its blob never reaches the object database (an
    # index entry would have written one)
    (repo / '.gitignore').unlink()
    blob = run_git(repo, 'hash-object', f'{runtime}').stdout.strip()
    assert prospective_tree(repo, 'lean', exclude=('lean/.lake',)) == edited
    assert run_git(repo, 'cat-file', '-e', blob, check=False).returncode != 0
    # the real index never changed
    assert run_git(repo, 'ls-files', '-s').stdout == index
    # excluded content the real index carries is dropped from the copy,
    # even when its staged and working copies disagree, and the real
    # entry stays put
    run_git(repo, 'add', '-f', 'lean/.lake/build/Basic.olean')
    runtime.write_text('rebuilt again\n', encoding='utf-8')
    forced = run_git(repo, 'ls-files', '-s').stdout
    assert prospective_tree(repo, 'lean', exclude=('lean/.lake',)) == edited
    assert run_git(repo, 'ls-files', '-s').stdout == forced
    # a prefix left without trackable content has no tree: git's reason surfaces
    source.unlink()
    with pytest.raises(RuntimeError, match='prefix lean/ not found'):
        prospective_tree(repo, 'lean', exclude=('lean/.lake',))
    # outside a checkout there is no prospective tree
    plain = tmp_path / 'plain'
    (plain / 'lean').mkdir(parents=True)
    assert prospective_tree(plain, 'lean') is None


@pytest.mark.parametrize('mark', ['--assume-unchanged', '--skip-worktree'])
def test_prospective_tree_hashes_entries_the_index_marks_as_unchanged(
    tmp_path: pathlib.Path,
    mark: str,
) -> None:
    """A marked entry is fingerprinted from its working bytes, mark kept.

    ``update-index`` trusts an ``assume-unchanged`` or ``skip-worktree``
    entry over the working file, so a copy of the index that kept the
    mark would name the committed tree for an edited input, or lose the
    entry outright: the id must follow the bytes on disk, matching an
    unmarked checkout of the same content, while the real index keeps
    its mark.
    """
    # a committed checkout whose one lean/ source carries the mark
    repo = tmp_path / 'repo'
    source = repo / 'lean' / 'Collatz' / 'Basic.lean'
    source.parent.mkdir(parents=True)
    source.write_text('theorem t : True := trivial\n', encoding='utf-8')
    run_git(repo, 'init', '-q', '-b', 'main')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'seed')
    committed = run_git(repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    run_git(repo, 'update-index', mark, 'lean/Collatz/Basic.lean')
    marked = run_git(repo, 'ls-files', '-v').stdout
    # the same edit in an unmarked clone names the expected tree
    clone = tmp_path / 'clone'
    run_git(tmp_path, 'clone', '-q', f'{repo}', f'{clone}')
    edit = 'theorem t : False := by sorry\n'
    (clone / 'lean' / 'Collatz' / 'Basic.lean').write_text(edit, encoding='utf-8')
    expected = prospective_tree(clone, 'lean')
    assert expected != committed
    # the marked checkout fingerprints to the same id
    source.write_text(edit, encoding='utf-8')
    assert prospective_tree(repo, 'lean') == expected
    # the real index keeps its mark
    assert run_git(repo, 'ls-files', '-v').stdout == marked
