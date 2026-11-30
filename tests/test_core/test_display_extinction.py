"""Test the tree-wide display-equality extinction gate."""

from __future__ import annotations

import pathlib
from fractions import Fraction

import pytest

from tools.core.display_extinction import (
    FIXTURE_VECTORS,
    OUT_OF_SCOPE,
    REGISTERED_IRRATIONAL,
    REPAIRED_SITES,
    audit_display_extinction,
    certify_irrational,
    regression_errors,
    scan_text,
)

from .._helpers import run_git, write_registered_displays

__all__ = [
    'test_exact_arithmetic_and_policy',
    'test_every_wrap_boundary_retains_original_line',
    'test_emphasis_parenthesized_equals_and_false_prefixes',
    'test_signed_exponent_hides_its_display',
    'test_typographic_minus_reads_as_minus',
    'test_fixture_exclusion_is_path_and_content_pinned',
    'test_eval_failure_is_a_diagnostic_not_a_traceback',
    'test_irrational_certificates_reject_perturbed_digits',
    'test_old_form_fixture_tree_fails_with_correct_directions',
    'test_library_canonicals_are_outside_the_scan',
    'test_dot_directory_files_are_outside_the_scan',
    'test_evidence_assets_are_outside_the_scan',
    'test_every_registered_site_deletion_fails',
    'test_regression_fixture_and_registered_tree_pass',
]


def test_exact_arithmetic_and_policy() -> None:
    """Test exact Fraction directions and the asymmetric repair policy."""
    result = scan_text(
        'fixture.md',
        '\n'.join(
            (
                '55/128 = 0.4296875',
                '41/24 = 1.70833...',
                '55/128 = 0.4297...',
                '13*39/256 = 1.98',
                '787/98 = 8.0306 (truncated)',
            )
        ),
    )
    assert result.issues == ()
    assert [hit.direction for hit in result.hits] == [
        'EXACT',
        'ROUND-DOWN',
        'ROUND-UP',
        'ROUND-DOWN',
        'ROUND-DOWN',
    ]
    assert [hit.offending for hit in result.hits] == [False, False, True, True, False]


@pytest.mark.parametrize(
    ('source', 'line'),
    [
        ('55\n/128 = 0.4297', 1),
        ('55/\n128 = 0.4297', 1),
        ('55/128\n= 0.4297', 1),
        ('55/128 =\n0.4297', 1),
        ('heading\n55/128 =\n0.4297', 2),
    ],
)
def test_every_wrap_boundary_retains_original_line(source: str, line: int) -> None:
    """Test numerator/slash/denominator/equals/decimal line boundaries."""
    result = scan_text('wrapped.md', source)
    assert result.issues == ()
    assert len(result.hits) == 1
    assert result.hits[0].line == line
    assert result.hits[0].direction == 'ROUND-UP'


def test_emphasis_parenthesized_equals_and_false_prefixes() -> None:
    """Test both convergence blind spots and the mandated nonmatches."""
    visible = scan_text(
        'fixture.md',
        '**Bold lead-in.** 27/64 = 0.421875\n25167/25000 (= 1.00668)\n',
    )
    assert len(visible.hits) == 2
    assert all(hit.direction == 'EXACT' for hit in visible.hits)
    hidden = scan_text(
        'fixture.md',
        'ln 2/97 = 0.0206\n'
        'Lambda-1/3 = 0.3333\n'
        'x * 1/2 = 0.5\n'
        '1/2 <= 0.5\n'
        '1/2 == 0.5\n'
        '1/2 = 5.0e-1\n',
    )
    assert hidden.hits == ()


@pytest.mark.parametrize(
    'source',
    [
        '3 * 10^-4 * 7/10 = 0.00021',
        '10^-4 * 7/10 = 0.00007',
        '2^+3 * 1/2 = 4.0',
        '10^ - 4 * 7/10 = 0.00007',
        '10^\N{MINUS SIGN}4 * 7/10 = 0.00007',
    ],
)
def test_signed_exponent_hides_its_display(source: str) -> None:
    """Test that the number after an exponent's sign starts no display."""
    result = scan_text('fixture.md', source + '\n')
    assert result.issues == ()
    assert result.hits == ()


@pytest.mark.parametrize('minus', ['-', '\N{MINUS SIGN}'])
def test_typographic_minus_reads_as_minus(minus: str) -> None:
    """Test that U+2212 parses, hides and signs exactly as the ASCII minus."""
    visible = scan_text('fixture.md', f'1/2 {minus} 3/1000 = 0.497\n')
    assert visible.issues == ()
    assert [hit.exact for hit in visible.hits] == [Fraction(497, 1000)]
    assert visible.hits[0].direction == 'EXACT'
    assert visible.hits[0].offending is False
    negative = scan_text('fixture.md', f'1/4 {minus} 1/2 = {minus}0.25\n')
    assert [hit.direction for hit in negative.hits] == ['EXACT']
    hidden = scan_text('fixture.md', f'Lambda{minus}1/3 = 0.3333\n')
    assert hidden.hits == ()


def test_fixture_exclusion_is_path_and_content_pinned() -> None:
    """Test that quoted syntax alone never exempts a display."""
    owner = 'wiki/theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/main.py'
    for _, display in FIXTURE_VECTORS:
        owned = scan_text(owner, f"'{display}'")
        assert len(owned.hits) == 1
        assert owned.hits[0].fixture is True
        elsewhere = scan_text('elsewhere.py', f"'{display}'")
        assert elsewhere.hits[0].fixture is False
        assert elsewhere.hits[0].offending is True
    quoted_defect = scan_text(
        'wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/main.py',
        "'273/640 = 0.4266'",
    )
    assert quoted_defect.hits[0].fixture is False
    assert quoted_defect.hits[0].offending is True


def test_eval_failure_is_a_diagnostic_not_a_traceback() -> None:
    """Test that a zero denominator is reported at its source line."""
    result = scan_text('broken.py', 'heading\n1/0 = 0.0\n')
    assert result.hits == ()
    assert len(result.issues) == 1
    assert result.issues[0].path == 'broken.py'
    assert result.issues[0].line == 2
    assert 'unexplained display parse' in result.issues[0].message
    assert result.issues[0].display == '1/0 = 0.0'


@pytest.mark.parametrize(
    ('kind', 'decimal', 'mode', 'bad'),
    [
        ('log3_minus_three_halves', '0.0849625', 'prefix', '0.0849624'),
        ('two_log3_minus_three', '0.16993', 'approx', '0.16980'),
        ('log5', '2.3219', 'prefix', '2.3218'),
        ('phi_minus_log3', '0.03307', 'prefix', '0.03306'),
        (
            'one_plus_log3_minus_log3_sq',
            '0.0728564',
            'approx',
            '0.0728562',
        ),
        ('log3_minus_one', '0.58496', 'prefix', '0.58495'),
    ],
)
def test_irrational_certificates_reject_perturbed_digits(
    kind: str, decimal: str, mode: str, bad: str
) -> None:
    """Test every exact enclosure family against a nearby false decimal."""
    assert certify_irrational(kind, decimal, mode).accepted is True
    assert certify_irrational(kind, bad, mode).accepted is False


def test_old_form_fixture_tree_fails_with_correct_directions(
    tmp_path: pathlib.Path,
) -> None:
    """Test rational and irrational old forms in a real scratch math tree."""
    math_root = tmp_path / 'wiki'
    math_root.mkdir()
    (math_root / 'old.md').write_text(
        '\n'.join(
            (
                '55/128 = 0.4297',
                '41/24 = 1.70833',
                '55\n/\n128\n=\n0.4297',
                '**Bold lead-in.** 55/128 = 0.4297',
                '25167/25000 (= 1.00669)',
                'log2(3)-3/2 = 0.0849625 bits/step',
            )
        )
        + '\n',
        encoding='utf-8',
    )
    report = audit_display_extinction(tmp_path, require_registered=False)
    assert report.clean is False
    assert [hit.direction for hit in report.offending] == [
        'ROUND-UP',
        'ROUND-DOWN',
        'ROUND-UP',
        'ROUND-UP',
        'ROUND-UP',
    ]
    assert any('forbidden bare irrational' in issue.message for issue in report.issues)


def test_library_canonicals_are_outside_the_scan(tmp_path: pathlib.Path) -> None:
    """Test the paper's decimals beside its PDF never count while its pages' do."""
    # the corpus root beside a library source folder: the held PDF, the
    # converter's canonical with the paper's own rounded display, and a result
    # page repeating it
    (tmp_path / 'wiki').mkdir()
    source = tmp_path / 'library' / 'author_2001_slug'
    source.mkdir(parents=True)
    (source / 'author_2001_slug.pdf').write_text('stub', encoding='utf-8')
    (source / 'author_2001_slug.md').write_text('55/128 = 0.4297\n', encoding='utf-8')
    (source / 'theorem_1.md').write_text('55/128 = 0.4297\n', encoding='utf-8')
    report = audit_display_extinction(tmp_path, require_registered=False)
    assert report.files_swept == 1
    assert [hit.path for hit in report.offending] == [
        'library/author_2001_slug/theorem_1.md'
    ]


def test_dot_directory_files_are_outside_the_scan(tmp_path: pathlib.Path) -> None:
    """Test the converter's records below .convert/ never count while pages do."""
    # a Git checkout, whose enumeration lists the files below a dot directory
    run_git(tmp_path, 'init', '-q')
    # the corpus root beside a library source folder: the converter's repair
    # record quoting the paper's rounded display, and a result page repeating it
    (tmp_path / 'wiki').mkdir()
    source = tmp_path / 'library' / 'author_2001_slug'
    record = source / '.convert' / 'author_2001_slug'
    record.mkdir(parents=True)
    (record / '_notes.md').write_text('55/128 = 0.4297\n', encoding='utf-8')
    (source / 'theorem_1.md').write_text('55/128 = 0.4297\n', encoding='utf-8')
    report = audit_display_extinction(tmp_path, require_registered=False)
    assert report.files_swept == 1
    assert [hit.path for hit in report.offending] == [
        'library/author_2001_slug/theorem_1.md'
    ]


def test_evidence_assets_are_outside_the_scan(tmp_path: pathlib.Path) -> None:
    """Test inputs and copies in evidence assets never count while pages do."""
    # a Git checkout, whose enumeration lists the untracked files below wiki/
    run_git(tmp_path, 'init', '-q')
    # a result page and its evidence program, a preserved tool copy in the
    # evidence assets, a review note in nested evidence assets, and a page in an
    # assets folder outside any evidence folder, each with one rounded display
    result = tmp_path / 'wiki' / 'theory' / 'L1_result'
    copy = result / 'evidence' / 'assets' / 'runtime' / 'tools' / 'core'
    review = result / 'evidence' / 'review' / 'assets'
    figures = tmp_path / 'wiki' / 'research' / 'assets'
    for folder in (copy, review, figures):
        folder.mkdir(parents=True)
    for path in (
        result / 'L1_result.md',
        result / 'evidence' / 'main.py',
        copy / 'display_extinction.py',
        review / 'report.md',
        figures / 'notes.md',
    ):
        path.write_text('55/128 = 0.4297\n', encoding='utf-8')
    report = audit_display_extinction(tmp_path, require_registered=False)
    assert report.files_swept == 3
    assert [hit.path for hit in report.offending] == [
        'wiki/research/assets/notes.md',
        'wiki/theory/L1_result/L1_result.md',
        'wiki/theory/L1_result/evidence/main.py',
    ]


def test_every_registered_site_deletion_fails(tmp_path: pathlib.Path) -> None:
    """Test every path-pinned rational and irrational deletion."""
    (tmp_path / 'wiki').mkdir()
    for site in REPAIRED_SITES:
        path = tmp_path / site.path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('deleted\n', encoding='utf-8')
        report = audit_display_extinction(tmp_path)
        assert any(
            issue.path == site.path and 'repaired bytes occur 0 times' in issue.message
            for issue in report.issues
        ), site
    for site in REGISTERED_IRRATIONAL:
        path = tmp_path / site.path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('deleted\n', encoding='utf-8')
        report = audit_display_extinction(tmp_path)
        assert any(
            issue.path == site.path
            and 'irrational bytes occur 0 times' in issue.message
            for issue in report.issues
        ), site


def test_regression_fixture_and_registered_tree_pass(tmp_path: pathlib.Path) -> None:
    """Test the self-fixture, disclosed scope, and a tree carrying the register."""
    assert regression_errors() == ()
    for display in OUT_OF_SCOPE:
        assert scan_text('<fixture>', display).hits == ()
    # a scratch tree holding exactly the registered bytes passes whole
    write_registered_displays(tmp_path)
    report = audit_display_extinction(tmp_path)
    assert report.clean, (report.offending, report.issues)
    assert len(report.hits) == sum(
        site.count for site in REPAIRED_SITES if site.parsed_display is not None
    )
