"""Test enumeration of the current content before staging."""

from __future__ import annotations

import json
import pathlib
import re

import pytest
import wiki.util.glob

from tools.core.files import (
    changed_paths,
    is_library_canonical,
    prospective_tree,
    readable_files,
    repository_files,
)

from .._helpers import run_git, write_page

__all__ = [
    'test_files_follow_unstaged_moves_and_ignore_scratch',
    'test_repository_files_never_follows_symlinks',
    'test_repository_files_omits_replaced_directory_symlinks',
    'test_repository_files_fails_when_git_is_missing',
    'test_repository_files_does_not_mask_git_errors',
    'test_readable_files_retains_source_checks_without_git',
    'test_readable_files_prefers_git_ignore_policy',
    'test_library_canonicals_are_markdown_beside_a_held_pdf',
    'test_library_canonical_slots_are_fenced_from_the_wiki_and_nothing_else',
    'test_prospective_tree_reads_the_working_tree_and_spares_the_index',
    'test_prospective_tree_rejects_non_top_level_roots',
    'test_prospective_tree_fails_when_git_is_missing',
    'test_prospective_tree_hashes_entries_the_index_marks_as_unchanged',
    'test_changed_paths_names_both_paths_of_a_rename',
]


def test_files_follow_unstaged_moves_and_ignore_scratch(tmp_path: pathlib.Path) -> None:
    """Deleted sources disappear, new destinations remain, and scratch is ignored."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    original = tmp_path / 'old.md'
    original.write_text('# Old\n', encoding='utf-8')
    run_git(tmp_path, 'add', 'old.md')
    moved = tmp_path / 'new.md'
    original.rename(moved)
    (tmp_path / '.gitignore').write_text('tmp/\n', encoding='utf-8')
    scratch = tmp_path / 'tmp'
    scratch.mkdir()
    (scratch / 'run.md').write_text('# Runtime\n', encoding='utf-8')
    assert repository_files(tmp_path) == [tmp_path / '.gitignore', moved]


def test_repository_files_never_follows_symlinks(tmp_path: pathlib.Path) -> None:
    """Test that internal, external, directory, and dangling links are omitted."""
    root = tmp_path / 'repo'
    root.mkdir()
    run_git(root, 'init', '-q', '-b', 'main')
    write_page(root / 'inside.txt', 'inside')
    write_page(root / 'directory' / 'nested.txt', 'nested')
    outside = write_page(tmp_path / 'outside.txt', 'outside')
    (root / 'inside-link').symlink_to('inside.txt')
    (root / 'directory-link').symlink_to('directory', target_is_directory=True)
    (root / 'outside-link').symlink_to(outside)
    (root / 'dangling-link').symlink_to('missing.txt')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    relative = {path.relative_to(root).as_posix() for path in repository_files(root)}
    assert relative == {'inside.txt', 'directory/nested.txt'}
    assert outside.read_text(encoding='utf-8') == 'outside\n'


@pytest.mark.parametrize('external', [False, True])
def test_repository_files_omits_replaced_directory_symlinks(
    tmp_path: pathlib.Path,
    external: bool,
) -> None:
    """Test tracked descendants of a replaced directory never follow its link."""
    root = tmp_path / 'repo'
    write_page(root / 'nested' / 'child' / 'tracked.txt', 'content')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    index = root / '.git' / 'index'
    before = (index.read_bytes(), index.stat().st_mtime_ns)
    destination = tmp_path / 'outside' if external else root / 'moved'
    (root / 'nested').rename(destination)
    (root / 'nested').symlink_to(destination, target_is_directory=True)
    relative = {path.relative_to(root).as_posix() for path in repository_files(root)}
    assert relative == (set() if external else {'moved/child/tracked.txt'})
    assert (index.read_bytes(), index.stat().st_mtime_ns) == before


def test_repository_files_fails_when_git_is_missing(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that unavailable Git cannot silently weaken repository coverage."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    monkeypatch.setenv('PATH', str(tmp_path / 'no-executables'))
    with pytest.raises(RuntimeError, match='git unavailable'):
        repository_files(tmp_path)


def test_repository_files_does_not_mask_git_errors(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that an enumeration failure never becomes weaker source coverage."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    broken = write_page(tmp_path / 'broken-index', 'broken')
    monkeypatch.setenv('GIT_INDEX_FILE', str(broken))
    with pytest.raises(RuntimeError, match='index file smaller than expected'):
        repository_files(tmp_path)


@pytest.mark.parametrize('missing_git', [False, True])
def test_readable_files_retains_source_checks_without_git(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    missing_git: bool,
) -> None:
    """Test the explicit read-only fallback excludes runtime and linked content."""
    root = tmp_path / 'plain'
    source = write_page(root / 'docs' / 'source.md', '# Source')
    outside = write_page(tmp_path / 'outside' / 'linked.md', '# Outside')
    write_page(root / 'tmp' / 'run.md', '# Runtime')
    write_page(root / '.hidden' / 'scratch.md', '# Hidden')
    write_page(root / 'node_modules' / 'vendor.md', '# Vendor')
    (root / 'linked.md').symlink_to(outside)
    (root / 'directory').symlink_to(outside.parent, target_is_directory=True)
    if missing_git:
        monkeypatch.setenv('PATH', str(tmp_path / 'no-executables'))
    with pytest.raises(RuntimeError):
        repository_files(root)
    assert readable_files(root) == [source]


def test_readable_files_prefers_git_ignore_policy(tmp_path: pathlib.Path) -> None:
    """Test read-only callers still follow Git coverage inside a checkout."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    ignore = write_page(tmp_path / '.gitignore', 'ignored.md')
    source = write_page(tmp_path / 'source.md', '# Source')
    write_page(tmp_path / 'ignored.md', '# Ignored')
    assert readable_files(tmp_path) == [ignore, source]


def test_library_canonicals_are_markdown_beside_a_held_pdf(
    tmp_path: pathlib.Path,
) -> None:
    """Test a canonical is markdown at a held PDF's stem inside a library folder."""
    # a library source folder holding its PDF, the canonical, and a result
    # page; a theory page beside a PDF of its own stem
    source = tmp_path / 'library' / 'author_2001_slug'
    canonical = write_page(source / 'author_2001_slug.md', '# The paper')
    (source / 'author_2001_slug.pdf').write_text('stub', encoding='utf-8')
    page = write_page(source / 'theorem_1.md', '# Theorem 1')
    theory = write_page(tmp_path / 'wiki' / 'theory' / 'notes.md', '# Notes')
    (tmp_path / 'wiki' / 'theory' / 'notes.pdf').write_text('stub', encoding='utf-8')
    assert is_library_canonical(tmp_path, canonical) is True
    assert is_library_canonical(tmp_path, page) is False
    assert is_library_canonical(tmp_path, theory) is False


def test_library_canonical_slots_are_fenced_from_the_wiki_and_nothing_else() -> None:
    """Every canonical slot of the real library matches a wiki exclude, no page does.

    ``wiki update`` adopts a bare ``.md`` as a page and writes front
    matter into it, so the slot beside every held PDF
    (``library/<folder>/<stem>.md``) must match an
    ``exclude.patterns`` glob of the library wiki -- a PDF whose slug
    carries no year needs its own line -- while no page at that depth
    without a sibling PDF may match one, or the fence would hide it.
    """
    # compile the library wiki's fence as the wiki tool does
    root = pathlib.Path(__file__).resolve().parents[2]
    wiki_root = root / 'library'
    settings = json.loads(
        (wiki_root / '.wiki' / 'settings.json').read_text(encoding='utf-8')
    )
    fence = [
        re.compile(wiki.util.glob.translate(pattern))
        for pattern in settings['exclude']['patterns']
    ]

    def fenced(path: pathlib.Path) -> bool:
        relative = path.relative_to(wiki_root).as_posix()
        return any(compiled.match(relative) for compiled in fence)

    # every held PDF's canonical slot is fenced
    library = wiki_root
    unfenced = [
        pdf.with_suffix('.md').relative_to(wiki_root).as_posix()
        for pdf in sorted(library.glob('*/*.pdf'))
        if not fenced(pdf.with_suffix('.md'))
    ]
    assert unfenced == []
    # no page at that depth without a sibling PDF is fenced
    hidden = [
        page.relative_to(wiki_root).as_posix()
        for page in sorted(library.glob('*/*.md'))
        if not is_library_canonical(root, page) and fenced(page)
    ]
    assert hidden == []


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


def test_prospective_tree_rejects_non_top_level_roots(tmp_path: pathlib.Path) -> None:
    """Test a nested root cannot certify a different top-level subtree."""
    root = tmp_path / 'repo'
    write_page(root / 'lean' / 'Top.lean', 'theorem top : True := trivial')
    nested = root / 'sub'
    write_page(nested / 'lean' / 'Nested.lean', 'theorem nested : True := trivial')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    index = root / '.git' / 'index'
    before = (index.read_bytes(), index.stat().st_mtime_ns)
    staged = run_git(root, 'diff', '--cached', '--binary').stdout
    with pytest.raises(RuntimeError, match='requires the repository root'):
        prospective_tree(nested, 'lean')
    assert (index.read_bytes(), index.stat().st_mtime_ns) == before
    assert run_git(root, 'diff', '--cached', '--binary').stdout == staged


def test_prospective_tree_fails_when_git_is_missing(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test absent Git raises a fingerprint failure instead of claiming no checkout."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    monkeypatch.setenv('PATH', str(tmp_path / 'no-executables'))
    with pytest.raises(RuntimeError, match='git unavailable'):
        prospective_tree(tmp_path, 'lean')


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


@pytest.mark.parametrize('rename', ['staged', 'intent to add'])
def test_changed_paths_names_both_paths_of_a_rename(
    tmp_path: pathlib.Path, rename: str
) -> None:
    """A rename in the index or in the working tree names its source and its destination."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    write_page(tmp_path / 'old.md', 'line one', 'line two', 'line three')
    write_page(tmp_path / 'kept.md', 'kept')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    if rename == 'staged':
        run_git(tmp_path, 'mv', 'old.md', 'new.md')
    else:
        # a rename git status reports in the working-tree column
        (tmp_path / 'old.md').rename(tmp_path / 'new.md')
        run_git(tmp_path, 'add', '-N', 'new.md')
    assert changed_paths(tmp_path) == ['new.md', 'old.md']
