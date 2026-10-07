"""Test this repository's closed tag vocabulary for problem pages."""

from __future__ import annotations

import pathlib

import pytest

import tools.core.problem_claims
from tools.constants import LIBRARY_DIR, PROBLEM_TAGS
from tools.core.problem_claims import lint_problem_claims

from .._helpers import write_page

__all__ = [
    'test_the_tag_vocabulary_is_the_library_shelves',
    'test_a_tag_outside_the_vocabulary_is_a_finding',
]

_REPOSITORY = pathlib.Path(__file__).resolve().parents[2]


def _problem(root: pathlib.Path, folder: str, tags: str) -> pathlib.Path:
    """Write an open problem page with the given tags under the problems tree."""
    return write_page(
        root / 'wiki/problems' / folder / '_index.md',
        '---',
        f'name: problems/{folder}',
        'desc: A synthetic question.',
        'status: open',
        'claim: none',
        f'tags: {tags}',
        '---',
        '',
        '***',
        '',
        '**Statement.** A synthetic question.',
    )


def test_the_tag_vocabulary_is_the_library_shelves() -> None:
    """The closed vocabulary names exactly the library's subject shelf pages."""
    shelves = sorted(
        path.stem
        for path in (_REPOSITORY / LIBRARY_DIR).glob('*.md')
        if path.stem not in ('_index', 'reading_routes')
    )
    assert PROBLEM_TAGS is not None
    assert sorted(PROBLEM_TAGS) == shelves


def test_a_tag_outside_the_vocabulary_is_a_finding(
    tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A tag outside the shelves is one finding naming the page; shelf names pass."""
    monkeypatch.setattr(
        tools.core.problem_claims, 'PROBLEM_TAGS', ('collatz', 'collatz_cycles')
    )
    _problem(tmp_path, 'alpha/p1', '[collatz]')
    _problem(tmp_path, 'alpha/p2', '[alpha]')
    findings, _ = lint_problem_claims(tmp_path)
    assert findings == [
        'wiki/problems/alpha/p2/_index.md: tags not in the vocabulary: alpha'
    ]
