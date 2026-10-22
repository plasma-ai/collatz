"""Behavior tests for the pre-commit exclude that keeps hooks off what they must not rewrite."""

from __future__ import annotations

import pathlib

import pytest

from tools.core.files import precommit_coverage

__all__ = [
    'test_hooks_skip_every_canonical_slot_and_convert_tree_but_not_result_pages',
    'test_hooks_skip_the_evidence_records_and_lean_apart_from_its_gate_surfaces',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
# real pages beside a canonical that the hooks must keep checking
_THEOREM = 'library/abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6.md'
_CARD = 'library/abram_lagarias_2014_3adic_cantor_intersections/_index.md'
# real evidence records and Lean files, each with whether the hooks skip it
_RECORDS = [
    # an evidence folder's assets, Markdown included, however deep the folder
    (
        'library/applegate_lagarias_1995_density_bounds_1/evidence/verify/theorem_1_2'
        '/assets/_index.md',
        True,
    ),
    (
        'wiki/theory/models_computation/L137_macro_step_cone/evidence/assets/certs'
        '/D_imod2.json',
        True,
    ),
    # the verify tree apart from its Markdown report pages
    (
        'library/duverney_1995_irrationalite_q_analogue_zeta_2/evidence/verify'
        '/statement_fidelity/subject.json',
        True,
    ),
    ('wiki/theory/g1_tower/L612_low_low_hop_census/evidence/verify/main.py', True),
    (
        'wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review'
        '/grade.md',
        False,
    ),
    # the Lean project apart from its README and the three gate scripts
    ('lean/README.md', False),
    ('lean/scripts/audit_selftest.sh', False),
    ('lean/scripts/gate.sh', False),
    ('lean/scripts/selftest_digest.sh', False),
    ('lean/scripts/selftest.stamp', True),
    ('lean/lakefile.toml', True),
    ('lean/Collatz/Core.lean', True),
]


def test_hooks_skip_every_canonical_slot_and_convert_tree_but_not_result_pages() -> (
    None
):
    """The hooks skip each PDF's slot and .convert/, and nothing beside."""
    # the configuration's top-level files and exclude patterns decide what reaches
    # the hooks
    covers = precommit_coverage(_ROOT)

    # the slot is the PDF's path with .md
    pdfs = sorted(_ROOT.glob('library/*/*.pdf'))
    assert len(pdfs) > 0
    slots = [pdf.with_suffix('.md').relative_to(_ROOT).as_posix() for pdf in pdfs]
    assert [slot for slot in slots if covers(slot)] == []

    # the converter's working directory beside the PDF is skipped as a whole
    convert = (
        f'{pathlib.PurePosixPath(slots[0]).parent}/.convert/{pdfs[0].stem}/page_1.md'
    )
    assert not covers(convert)

    # result pages and the card stay under the hooks
    for page in (_THEOREM, _CARD):
        assert (_ROOT / page).is_file(), page
        assert covers(page), page


@pytest.mark.parametrize(('page', 'skipped'), _RECORDS)
def test_hooks_skip_the_evidence_records_and_lean_apart_from_its_gate_surfaces(
    page: str, skipped: bool
) -> None:
    """The hooks skip the records and keep the pages."""
    assert (_ROOT / page).is_file(), page
    assert precommit_coverage(_ROOT)(page) is not skipped
