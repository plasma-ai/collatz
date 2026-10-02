"""Test the ``tools.core.audits`` module."""

from __future__ import annotations

import pathlib

import pytest

from tools.core.audits import audit_lead_pages

from .._helpers import run_git, write_page

__all__ = [
    'test_valid_lead_page_passes',
    'test_closed_lead_with_the_desc_prefix_passes',
    'test_each_metadata_defect_is_one_finding',
    'test_frontmatter_defects_end_the_page_checks',
    'test_findings_name_every_defect_of_a_page',
    'test_only_direct_lead_indexes_under_the_math_root_are_audited',
    'test_target_fields_and_forbidden_keys_are_parameters',
    'test_audit_requires_a_math_root_inside_a_checkout',
]

#: the lead page the tests write, repository-relative
_PAGE = 'collatz/research/leads/first/_index.md'

#: valid lead metadata lines
_STATE = 'research_state: candidate'
_REVIEW = 'review_status: unreviewed'
_PROBLEMS = ('problems:', '- 158')
_VALID = (_STATE, _REVIEW, *_PROBLEMS)

#: a closed lead's metadata lines, its desc prefix apart
_CLOSED = ('research_state: closed', _REVIEW, *_PROBLEMS)

#: the vocabularies as the findings spell them
_STATES = 'candidate, ready, blocked, deferred, closed'
_REVIEWS = 'unreviewed, reviewed, needs_update'
_TARGETS = 'a nonempty list of distinct positive integers'
_OUTCOMES = 'resolved, refuted, superseded, no longer applicable'

#: the two desc prefix findings
_UNPREFIXED = (
    "desc must begin with 'Closed (<outcome>): ' while research_state is closed"
    f' (outcome one of {_OUTCOMES})'
)
_PREFIXED = "desc begins with 'Closed (<outcome>): ' while research_state is not closed"


# ------ fixtures


@pytest.fixture
def repository(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with a mathematics root and an ignored lead."""
    root = tmp_path / 'repo'
    write_page(root / '.gitignore', 'tmp/', '**/leads/ignored/')
    write_page(root / 'collatz' / '_index.md', '# collatz')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


# ------ one page


@pytest.mark.parametrize(
    argnames='reviewed',
    argvalues=[(), ('last_reviewed: 2026-09-21',), ("last_reviewed: '2026-09-21'",)],
    ids=['undated', 'date', 'quoted date'],
)
def test_valid_lead_page_passes(
    repository: pathlib.Path,
    reviewed: tuple[str, ...],
) -> None:
    """Test that a page with the keys, the vocabulary and a calendar date passes."""
    _lead(repository, 'first', *_VALID, *reviewed)
    assert audit_lead_pages(repository, target_fields=('problems',)) == (
        [],
        ['lead audit: 1 lead page(s), 0 finding(s)'],
    )


@pytest.mark.parametrize(
    argnames='desc',
    argvalues=[
        ('desc: |', '  Closed (resolved): The target is settled.'),
        ('desc: |', '  Closed (refuted): The route fails.'),
        ('desc: |', '  Closed (superseded): A later lead replaces it.'),
        ('desc: |', '  Closed (no longer applicable): The premise changed.'),
        ("desc: 'Closed (resolved): The target is settled.'",),
    ],
    ids=['resolved', 'refuted', 'superseded', 'no longer applicable', 'quoted'],
)
def test_closed_lead_with_the_desc_prefix_passes(
    repository: pathlib.Path,
    desc: tuple[str, ...],
) -> None:
    """Test that a closed lead passes with each outcome, as a block or quoted scalar."""
    _lead(repository, 'first', *_CLOSED, *desc)
    assert audit_lead_pages(repository, target_fields=('problems',)) == (
        [],
        ['lead audit: 1 lead page(s), 0 finding(s)'],
    )


@pytest.mark.parametrize(
    argnames=('lines', 'message'),
    argvalues=[
        # the two states, missing and outside their vocabularies
        ((_REVIEW, *_PROBLEMS), f'missing research_state (one of {_STATES})'),
        (
            ('research_state: active', _REVIEW, *_PROBLEMS),
            f"research_state 'active' is not one of {_STATES}",
        ),
        ((_STATE, *_PROBLEMS), f'missing review_status (one of {_REVIEWS})'),
        (
            (_STATE, 'review_status: pending', *_PROBLEMS),
            f"review_status 'pending' is not one of {_REVIEWS}",
        ),
        # the closed desc prefix: absent, malformed, or on an unclosed lead
        (_CLOSED, _UNPREFIXED),
        ((*_CLOSED, 'desc: The target is settled.'), _UNPREFIXED),
        ((*_CLOSED, "desc: 'Closed lead (resolved): settled.'"), _UNPREFIXED),
        ((*_CLOSED, "desc: 'Closed (abandoned): settled.'"), _UNPREFIXED),
        ((*_CLOSED, "desc: 'closed (resolved): settled.'"), _UNPREFIXED),
        ((*_CLOSED, 'desc: Closed (resolved) settled.'), _UNPREFIXED),
        (
            (*_CLOSED, 'desc: |', '  Settled.', '  Closed (resolved): later.'),
            _UNPREFIXED,
        ),
        ((*_VALID, "desc: 'Closed (refuted): The route fails.'"), _PREFIXED),
        ((*_VALID, 'desc: |', '  Closed (superseded): Replaced.'), _PREFIXED),
        # the review date: a timestamp, a word and a non-date are not dates
        (
            (*_VALID, 'last_reviewed: 2026-09-21T06:23:49Z'),
            'last_reviewed must be a calendar date YYYY-MM-DD',
        ),
        (
            (*_VALID, 'last_reviewed: soon'),
            'last_reviewed must be a calendar date YYYY-MM-DD',
        ),
        (
            (*_VALID, "last_reviewed: '2026-13-01'"),
            'last_reviewed must be a calendar date YYYY-MM-DD',
        ),
        # the target field, missing and in every rejected shape
        ((_STATE, _REVIEW), f'missing problems ({_TARGETS})'),
        ((_STATE, _REVIEW, 'problems: []'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, 'problems: 158'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, 'problems: [158, 158]'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, 'problems: [0]'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, 'problems: [-3]'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, 'problems: [true]'), f'problems must be {_TARGETS}'),
        ((_STATE, _REVIEW, "problems: ['158']"), f'problems must be {_TARGETS}'),
        # the key the lead metadata replaces
        ((*_VALID, 'status: open'), "forbidden key 'status'"),
    ],
    ids=[
        'no state',
        'unknown state',
        'no review',
        'unknown review',
        'no desc',
        'unprefixed desc',
        'long form',
        'unknown outcome',
        'lowercase',
        'no colon',
        'later line',
        'prefixed candidate',
        'prefixed block',
        'timestamp',
        'word',
        'bad month',
        'no problems',
        'empty',
        'scalar',
        'repeated',
        'zero',
        'negative',
        'boolean',
        'strings',
        'status',
    ],
)
def test_each_metadata_defect_is_one_finding(
    repository: pathlib.Path,
    lines: tuple[str, ...],
    message: str,
) -> None:
    """Test that each missing or invalid key is exactly one finding naming its page."""
    _lead(repository, 'first', *lines)
    assert audit_lead_pages(repository, target_fields=('problems',)) == (
        [f'{_PAGE}: {message}'],
        ['lead audit: 1 lead page(s), 1 finding(s)'],
    )


@pytest.mark.parametrize(
    argnames=('lines', 'message'),
    argvalues=[
        (('# First lead', '', 'No frontmatter.'), 'missing or unclosed frontmatter'),
        (('---', *_VALID), 'missing or unclosed frontmatter'),
        (('---', '- a list', '---'), 'frontmatter must be a YAML mapping'),
        (('---', '1: numeric key', '---'), 'frontmatter keys must be strings'),
        (
            ('---', *_VALID, 'research_state: ready', '---'),
            "duplicate YAML key 'research_state'",
        ),
        (('---', 'problems: [', '---'), 'invalid YAML frontmatter: '),
    ],
    ids=['missing', 'unclosed', 'sequence', 'numeric key', 'duplicate', 'invalid'],
)
def test_frontmatter_defects_end_the_page_checks(
    repository: pathlib.Path,
    lines: tuple[str, ...],
    message: str,
) -> None:
    """Test that unreadable frontmatter is one finding and no key is then checked."""
    write_page(repository / _PAGE, *lines, '', '***')
    findings, notes = audit_lead_pages(repository, target_fields=('problems',))
    assert len(findings) == 1
    assert findings[0].startswith(f'{_PAGE}: {message}')
    assert notes == ['lead audit: 1 lead page(s), 1 finding(s)']


def test_findings_name_every_defect_of_a_page(repository: pathlib.Path) -> None:
    """Test that one page's defects are separate findings, in key order."""
    _lead(repository, 'first', 'status: open', 'problems: []')
    assert audit_lead_pages(repository, target_fields=('problems',)) == (
        [
            f'{_PAGE}: missing research_state (one of {_STATES})',
            f'{_PAGE}: missing review_status (one of {_REVIEWS})',
            f'{_PAGE}: problems must be {_TARGETS}',
            f"{_PAGE}: forbidden key 'status'",
        ],
        ['lead audit: 1 lead page(s), 4 finding(s)'],
    )


# ------ scope


def test_only_direct_lead_indexes_under_the_math_root_are_audited(
    repository: pathlib.Path,
) -> None:
    """Test which indexes are lead pages: direct children of a leads folder only."""
    leads = repository / 'collatz' / 'research' / 'leads'
    # the lead pages: direct children of any leads/ under the mathematics root
    _lead(repository, 'first', *_VALID)
    write_page(
        repository / 'collatz' / 'theory' / 'area' / 'leads' / 'other' / '_index.md',
        '---',
        *_VALID,
        '---',
    )
    # the collection index, deeper indexes, other pages and hidden folders
    write_page(leads / '_index.md', '# leads')
    write_page(leads / 'first' / 'deeper' / '_index.md', '# deeper')
    write_page(leads / 'first' / 'evidence' / '_index.md', '# evidence')
    write_page(leads / 'second' / 'notes.md', '# not an index')
    write_page(repository / 'collatz' / '.hidden' / 'leads' / 'x' / '_index.md', '# x')
    # a leads folder outside the mathematics root, and an ignored lead
    write_page(repository / 'wiki' / 'leads' / 'x' / '_index.md', '# x')
    write_page(leads / 'ignored' / '_index.md', '# ignored')
    assert audit_lead_pages(repository, target_fields=('problems',)) == (
        [],
        ['lead audit: 2 lead page(s), 0 finding(s)'],
    )


def test_target_fields_and_forbidden_keys_are_parameters(
    repository: pathlib.Path,
) -> None:
    """Test that the target fields and the forbidden keys come from the caller."""
    _lead(repository, 'first', _STATE, _REVIEW, 'status: open', 'targets: [1, 2]')
    assert audit_lead_pages(repository, target_fields=(), forbidden_keys=()) == (
        [],
        ['lead audit: 1 lead page(s), 0 finding(s)'],
    )
    findings, _ = audit_lead_pages(
        repository, target_fields=('targets', 'routes'), forbidden_keys=('targets',)
    )
    assert findings == [
        f'{_PAGE}: missing routes ({_TARGETS})',
        f"{_PAGE}: forbidden key 'targets'",
    ]


def test_audit_requires_a_math_root_inside_a_checkout(
    tmp_path: pathlib.Path,
) -> None:
    """Test that a missing root, mathematics root or checkout is an error, not a quiet pass."""
    with pytest.raises(NotADirectoryError, match='No repository at'):
        audit_lead_pages(tmp_path / 'missing')
    with pytest.raises(FileNotFoundError, match='No collatz/ root'):
        audit_lead_pages(tmp_path)
    (tmp_path / 'collatz').mkdir()
    with pytest.raises(RuntimeError, match='not a git repository'):
        audit_lead_pages(tmp_path)


# ------ helpers


def _lead(root: pathlib.Path, name: str, *lines: str) -> pathlib.Path:
    """Write a lead page under the research leads folder from its frontmatter lines."""
    return write_page(
        root / 'collatz' / 'research' / 'leads' / name / '_index.md',
        '---',
        *lines,
        '---',
        '',
        '***',
    )
