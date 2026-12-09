"""Test the ``tools.core.reflint`` module."""

from __future__ import annotations

import json
import pathlib

import pytest

from tools.constants import MATH_DIR
from tools.core.ledger import write_views
from tools.core.reflint import lint_references

from .._helpers import run_git, write_claim, write_page

__all__ = [
    'test_clean_repository_lints_clean_with_skip_notes',
    'test_reference_checks_remain_available_without_git',
    'test_broken_and_absolute_references_are_findings',
    'test_code_blocks_and_external_targets_never_count',
    'test_a_fence_is_indented_three_spaces_at_most',
    'test_indented_code_is_masked_outside_a_list_item',
    'test_bracketed_products_in_indented_formulas_are_not_links',
    'test_references_climbing_out_of_the_repository_are_findings',
    'test_a_page_that_is_not_utf8_is_a_finding_and_the_rest_are_linted',
    'test_library_canonicals_are_outside_the_markdown_sweeps',
    'test_generated_views_must_regenerate_to_an_empty_diff',
    'test_research_has_no_required_ladder_taxonomy',
    'test_lean_manifest_and_tier_two_claims_name_each_other',
    'test_manifest_kernel_dependencies_must_be_disclosed',
    'test_manifest_surface_joins_coherently_with_claim_status',
    'test_manifest_compiler_axioms_and_the_card_key_require_each_other',
    'test_compiler_assumption_is_independent_of_tier_and_status',
    'test_machine_local_references_are_findings_in_tracked_files',
    'test_unstaged_moves_and_new_pages_are_checked',
    'test_machine_local_sweep_exempts_worktrees_but_sweeps_guides',
    'test_generic_runtime_roots_are_portable_documentation',
    'test_depends_on_ids_must_name_existing_claims',
    'test_cited_standings_must_agree_with_the_ledger',
    'test_a_list_of_cited_claims_must_agree_with_the_ledger',
    'test_a_status_citation_negated_in_its_own_clause_is_not_live',
    'test_retired_conventions_paths_are_findings_outside_listed_records',
    'test_swap_note_markers_belong_to_the_verification_guide_alone',
    'test_reserved_conventions_names_at_the_mathematics_root_are_findings',
    'test_inline_markdown_links_are_checked_outside_the_wiki_roots',
]


# a manifest row field left out entirely (not set to null)
_MISSING = object()


@pytest.fixture
def repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a minimal healthy repository: the mathematics and conventions roots (wiki/ and docs/), current ledger."""
    # build the two wiki roots with a cross-root link each way
    write_page(
        tmp_path / 'docs' / 'anatomy.md',
        '# anatomy',
        '',
        'Claims live in [math](../wiki/lemmas.md).',
    )
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    write_page(
        tmp_path / 'wiki' / 'theory' / 'wall' / 'L1_first' / '_proof.md',
        '# proof',
        '',
        'The law is [anatomy](../../../../docs/anatomy.md); see the',
        '[statement](_index.md) and the [ledger](../../../lemmas.md).',
    )
    # generate the current ledger
    write_views(tmp_path / 'wiki')
    return tmp_path


def write_entry(
    parent: pathlib.Path,
    rung: str,
    slug: str,
    status: str | None,
) -> pathlib.Path:
    """Write one ladder entry's ``_index.md`` on ``parent``'s ``rung`` folder."""
    # render the frontmatter (the status key omitted when None)
    lines = ['---', f'name: {slug}', 'tags: []', 'sources: []']
    if status is not None:
        lines.append(f'status: {status}')
    lines.extend(['---', '', f'# {slug}'])
    # write the entry index
    return write_page(parent / rung / slug / '_index.md', *lines)


def compiler_axiom(claim_id: int, role: str) -> dict[str, str]:
    """Build the manifest record of one compiler axiom ``native_decide`` mints."""
    # the axiom is named after the declaration it was minted in
    declaration = f'Collatz.L{claim_id}.{role}'
    return {
        'axiom': f'{declaration}._native.native_decide.ax_1',
        'declaration': declaration,
        'module': f'Collatz.Wall.L{claim_id}',
    }


def write_manifest(
    root: pathlib.Path,
    declared: list[str],
    *rows: dict[str, object],
) -> pathlib.Path:
    """Write an object-form manifest declaring ``declared`` with claim ``rows``."""
    # the lean corpus exists once its directory does
    return write_page(
        root / 'lean' / 'Manifest.json',
        json.dumps({'declarations': declared, 'compiler': [], 'claims': list(rows)}),
    )


def test_clean_repository_lints_clean_with_skip_notes(repo: pathlib.Path) -> None:
    """Test that a healthy repository reports no issues, only skip notes."""
    report = lint_references(repo)
    assert report.issues == ()
    assert 'lean/ absent; manifest cross-check skipped' in report.notes
    # a scratch tree is not a git checkout: the machine-local sweep skips
    assert 'not a git checkout; machine-local sweep skipped' in report.notes
    assert report.clean is True


def test_reference_checks_remain_available_without_git(
    repo: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test missing Git preserves read-only findings and names the skipped sweep."""
    write_page(repo / 'docs' / 'broken.md', 'See [missing](absent.md).')
    monkeypatch.setenv('PATH', str(repo / 'no-executables'))
    report = lint_references(repo)
    assert "docs/broken.md:1: broken reference 'absent.md'" in report.issues
    assert 'git unavailable; machine-local sweep skipped' in report.notes
    assert 'not a git checkout; machine-local sweep skipped' not in report.notes


def test_broken_and_absolute_references_are_findings(repo: pathlib.Path) -> None:
    """Test that unresolvable and absolute targets report file:line findings."""
    # add a page with one broken, one absolute, and one anchored-broken link
    write_page(
        repo / 'docs' / 'method.md',
        '# method',
        '',
        'See [missing](no_such_page.md) for nothing.',
        '',
        'See [absolute](/etc/hosts) for leakage.',
        'See [anchored](../wiki/nope.md#section) for anchors.',
    )
    report = lint_references(repo)
    assert report.clean is False
    issue_count = len(report.issues)
    assert issue_count == 3, report.issues
    # findings carry the file, line, and offending target
    assert "docs/method.md:3: broken reference 'no_such_page.md'" in report.issues
    assert "docs/method.md:5: absolute path reference '/etc/hosts'" in report.issues
    assert (
        "docs/method.md:6: broken reference '../wiki/nope.md#section'" in report.issues
    )


def test_code_blocks_and_external_targets_never_count(repo: pathlib.Path) -> None:
    """Test that fenced blocks, inline code, anchors, and URLs are out of scope."""
    # add a page whose only link-shaped text is exempt
    write_page(
        repo / 'docs' / 'examples.md',
        '# examples',
        '',
        'Visit [the site](https://example.org) or [mail us](mailto:a@b.c).',
        'Jump to [the top](#examples).',
        '',
        '```markdown',
        'A fenced [example](broken_in_fence.md) link.',
        '```',
        '',
        'An inline `[example](broken_in_span.md)` link.',
    )
    report = lint_references(repo)
    assert report.issues == ()


def test_a_fence_is_indented_three_spaces_at_most(repo: pathlib.Path) -> None:
    """Test that an indented code block holding a fence-shaped line opens no fence."""
    page = f'{MATH_DIR}/research/notes.md'
    write_page(
        repo / page,
        '# notes',
        '',
        '   ```',
        '   A fenced [example](fenced_missing.md) link, three spaces in.',
        '   ```',
        '',
        '    ``` four spaces in: an indented code block, not a fence',
        '',
        'See [gone](missing.md).',
    )
    report = lint_references(repo)
    assert report.issues == (f"{page}:9: broken reference 'missing.md'",)


def test_indented_code_is_masked_outside_a_list_item(repo: pathlib.Path) -> None:
    """Test that a link in an indented code block is a mention, in a list item a link."""
    page = f'{MATH_DIR}/research/notes.md'
    write_page(
        repo / page,
        '# notes',
        '',
        '    See the [old page](indented_missing.md) as filed.',
        '    A [second](also_missing.md) line, and after a blank line',
        '',
        '    a [third](still_missing.md) one, still the block.',
        '\tA tab-indented [fourth](tab_missing.md) line is the block too.',
        'A paragraph closes the block; its [link](missing.md) counts,',
        '    and four spaces inside it open no block: [here](paragraph_missing.md).',
        '',
        '- An item whose continuation indents as far:',
        '',
        '    a [continuation](list_missing.md) line, no code,',
        '    1. a nested [item](nested_missing.md),',
        '',
        '  and its [second paragraph](item_missing.md).',
        '',
        'Prose closes the item.',
        '',
        '    Code again: [gone](code_missing.md).',
    )
    report = lint_references(repo)
    assert report.issues == (
        f"{page}:8: broken reference 'missing.md'",
        f"{page}:9: broken reference 'paragraph_missing.md'",
        f"{page}:13: broken reference 'list_missing.md'",
        f"{page}:14: broken reference 'nested_missing.md'",
        f"{page}:16: broken reference 'item_missing.md'",
    )


def test_bracketed_products_in_indented_formulas_are_not_links(
    repo: pathlib.Path,
) -> None:
    """Test that a bracket times a parenthesis in an indented formula is no link."""
    # displayed estimates, one wrapped onto a deeper continuation and two set
    # after case paragraphs whose bold opening is no list marker
    page = f'{MATH_DIR}/research/notes.md'
    write_page(
        repo / page,
        '# notes',
        '',
        'Since `n<=2t` and `k<=a`,',
        '',
        '    K<(2t+5)a+5L+5',
        '      <[(2t+5)/(t-4)](4L+1)+5L+5<15L+8.       (9+)',
        '',
        '**B: `u>1` and `s>=t/2`.** Here `v<1`. Therefore',
        '',
        '    K<5(L+1)+[(8+12s)/(s-8/5)](L+2)<20L+34.',
        '',
        '**C: `u>1` and `s<t/2`.** As `n<3t/2`, (7-) now implies',
        '',
        '    K<[5+40(8+6t)/(13t-64)](L+1)<27(L+1).',
        '',
        'See [gone](missing.md).',
    )
    report = lint_references(repo)
    assert report.issues == (f"{page}:16: broken reference 'missing.md'",)


@pytest.mark.parametrize(
    argnames=('text', 'target'),
    argvalues=[
        # a relative link to a file beside the repository
        ('See [the note](../../outside.md).', '../../outside.md'),
        # a link that leaves and comes back in through the checkout's folder name
        ('See [the law](../../repo/docs/anatomy.md).', '../../repo/docs/anatomy.md'),
    ],
    ids=['beside', 'back-in'],
)
def test_references_climbing_out_of_the_repository_are_findings(
    tmp_path: pathlib.Path, text: str, target: str
) -> None:
    """Test that a link climbing above the root is a finding even where its target exists."""
    # a repository beside a file the climbing links reach on this machine
    root = tmp_path / 'repo'
    write_page(root / 'docs' / 'anatomy.md', '# anatomy')
    write_page(tmp_path / 'outside.md', '# outside')
    write_page(root / 'docs' / 'guide.md', '# guide', '', text)
    report = lint_references(root)
    assert report.issues == (
        f'docs/guide.md:3: reference outside the repository {target!r}',
    )


def test_a_page_that_is_not_utf8_is_a_finding_and_the_rest_are_linted(
    repo: pathlib.Path,
) -> None:
    """Test an undecodable page is a finding in its place, not a lint abort."""
    # a Latin-1 page holding a broken link, beside a UTF-8 page with one
    (repo / 'docs' / 'latin.md').write_bytes(b'# caf\xe9\n\nSee [x](missing.md).\n')
    write_page(repo / 'docs' / 'broken.md', 'See [gone](absent.md).')
    # a non-UTF-8 generated view and manifest are findings, not lint aborts
    (repo / 'wiki' / 'standing.md').write_bytes(b'\xff\xfe')
    (repo / 'lean').mkdir()
    (repo / 'lean' / 'Manifest.json').write_bytes(b'\xff\xfe')
    report = lint_references(repo)
    assert (
        'docs/latin.md:1: not UTF-8 text (invalid continuation byte)' in report.issues
    )
    assert "docs/broken.md:1: broken reference 'absent.md'" in report.issues
    assert (
        'wiki/standing.md:1: stale generated standing view (run `collatz ledger`)'
        in report.issues
    )
    assert any(
        issue.startswith('lean/Manifest.json:1: not UTF-8 text (')
        for issue in report.issues
    ), report.issues


def test_library_canonicals_are_outside_the_markdown_sweeps(
    repo: pathlib.Path,
) -> None:
    """Test the paper's text beside its PDF is never a finding while its pages are."""
    # a library source folder: the held PDF, the converter's canonical
    # carrying the paper's LaTeX brackets and a figure link, and a result
    # page with a broken link
    source = repo / 'library' / 'author_2001_slug'
    write_page(
        source / 'author_2001_slug.md',
        '# The paper',
        '',
        'Write $[[z]]$ for the integer part of $z$; see ![Figure 1](figure_1.png).',
    )
    (source / 'author_2001_slug.pdf').write_text('stub', encoding='utf-8')
    write_page(source / 'theorem_1.md', '# Theorem 1', '', 'See [absent](absent.md).')
    report = lint_references(repo)
    assert report.issues == (
        "library/author_2001_slug/theorem_1.md:3: broken reference 'absent.md'",
    )


def test_generated_views_must_regenerate_to_an_empty_diff(
    repo: pathlib.Path,
) -> None:
    """Test that a missing or stale view is a finding, by name, until regenerated."""
    # a grown corpus leaves both views stale, each its own finding
    write_claim(repo / 'wiki', 'wall', 2, 'second')
    report = lint_references(repo)
    assert report.issues == (
        'wiki/lemmas.md:1: stale generated ledger (run `collatz ledger`)',
        'wiki/standing.md:1: stale generated standing view (run `collatz ledger`)',
    )
    # a missing ledger is a finding too
    (repo / 'wiki' / 'lemmas.md').unlink()
    report = lint_references(repo)
    assert (
        'wiki/lemmas.md:1: missing generated ledger (run `collatz ledger`)'
        in report.issues
    )
    # regeneration clears both
    write_views(repo / 'wiki')
    report = lint_references(repo)
    assert report.clean is True, report.issues
    # a hand edit to the standing view alone is its own finding
    standing = repo / 'wiki' / 'standing.md'
    standing.write_text(
        standing.read_text(encoding='utf-8') + 'hand edit\n', encoding='utf-8'
    )
    report = lint_references(repo)
    assert report.issues == (
        'wiki/standing.md:1: stale generated standing view (run `collatz ledger`)',
    )
    # so is a missing standing view
    standing.unlink()
    report = lint_references(repo)
    assert report.issues == (
        'wiki/standing.md:1: missing generated standing view (run `collatz ledger`)',
    )
    write_views(repo / 'wiki')
    # a malformed claim surfaces as findings instead of a crash
    write_claim(repo / 'wiki', 'wall', 3, 'broken', status='wrong')
    report = lint_references(repo)
    assert any(
        "wiki/theory/wall/L3_broken/_index.md: invalid status 'wrong'" in issue
        for issue in report.issues
    ), report.issues


def test_research_has_no_required_ladder_taxonomy(repo: pathlib.Path) -> None:
    """Research accepts free-form pages and optional topic folders."""
    research = repo / 'wiki' / 'research' / 'wall' / 'question_l1'
    write_page(
        research / 'notes.md', '# An unfinished approach', '', 'A useful question.'
    )
    write_entry(research, 'leads', 'idea', None)
    write_entry(research, 'routes', 'idea', 'exploratory')
    write_entry(research / 'leads' / 'idea', 'routes', 'subquestion', None)
    report = lint_references(repo)
    assert report.clean, report.issues


def test_lean_manifest_and_tier_two_claims_name_each_other(
    repo: pathlib.Path,
) -> None:
    """Test the two-way check between tier-2 claims and the lean manifest."""
    # promote the claim to tier 2 and stand up a lean corpus
    claim_index = repo / 'wiki' / 'theory' / 'wall' / 'L1_first' / '_index.md'
    content = claim_index.read_text(encoding='utf-8')
    content = content.replace(
        'status: open', 'status: proved\ntier: 2\nlean: Collatz.L1.claim'
    )
    claim_index.write_text(content, encoding='utf-8')
    write_views(repo / 'wiki')
    (repo / 'lean').mkdir()
    # a lean corpus without its manifest is a finding
    report = lint_references(repo)
    assert any('missing manifest' in issue for issue in report.issues)
    # a matched manifest lints clean, with no skip note
    manifest = repo / 'lean' / 'Manifest.json'
    row = {'id': 'L1', 'compiler': [], 'depends': []}
    manifest.write_text(
        json.dumps(
            {
                'declarations': [
                    {'name': 'Collatz.L1.statement'},
                    {'name': 'Collatz.L1.claim'},
                ],
                'claims': [row],
            }
        ),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert report.clean is True, report.issues
    assert [n for n in report.notes if 'machine-local' not in n] == []
    # a manifest without the claims array is malformed
    manifest.write_text(
        json.dumps({'declarations': ['Collatz.L1.statement', 'Collatz.L1.claim']}),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert any('claims must be a list' in issue for issue in report.issues)
    # a tier-2 claim missing from the manifest is a finding
    manifest.write_text(
        json.dumps({'declarations': ['Collatz.L1.statement'], 'claims': [row]}),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert any(
        "'Collatz.L1.claim' not in lean/Manifest.json" in issue
        for issue in report.issues
    ), report.issues
    # a claim-surface declaration without any claim is a finding;
    # non-surface declarations never require one
    declared = [
        'Collatz.L1.statement',
        'Collatz.L1.claim',
        'Collatz.L9.statement',
        'Collatz.Core.aux',
    ]
    manifest.write_text(
        json.dumps(
            {
                'declarations': declared,
                'claims': [row, {'id': 'L9', 'compiler': [], 'depends': []}],
            }
        ),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert any('has no claim L9' in issue for issue in report.issues), report.issues
    assert not any('Collatz.Core.aux' in issue for issue in report.issues)
    # a surfaced declaration without its claim row is malformed
    manifest.write_text(
        json.dumps({'declarations': declared, 'claims': [row]}), encoding='utf-8'
    )
    report = lint_references(repo)
    assert any(
        "'Collatz.L9.statement' has no claim row" in issue for issue in report.issues
    ), report.issues
    # the plain declaration array and a malformed object are findings, not
    # crashes
    manifest.write_text(json.dumps(['Collatz.L1.statement']), encoding='utf-8')
    report = lint_references(repo)
    assert any('expected a JSON object' in issue for issue in report.issues)
    manifest.write_text('{"declarations": 3}', encoding='utf-8')
    report = lint_references(repo)
    assert any('expected a JSON object' in issue for issue in report.issues)


@pytest.mark.parametrize(
    ('page_deps', 'manifest_deps', 'issue'),
    [
        # a disclosed kernel dependency lints clean
        (['L1'], ['L1'], None),
        # an undisclosed kernel dependency is a finding naming both ends
        ([], ['L1'], 'kernel dependency L1'),
        # the page may disclose more (existing) claims than the kernel
        # graph records
        (['L1', 'L3'], ['L1'], None),
        # a row without recorded dependencies gates nothing
        ([], [], None),
    ],
)
def test_manifest_kernel_dependencies_must_be_disclosed(
    tmp_path: pathlib.Path,
    page_deps: list[str],
    manifest_deps: list[str],
    issue: str | None,
) -> None:
    """Test that manifest-recorded kernel dependencies appear in depends_on."""
    # two proved claims (plus a third for over-disclosure); L2's kernel
    # proof consumes L1 per the manifest
    write_claim(tmp_path / 'wiki', 'wall', 3, 'third')
    write_claim(
        tmp_path / 'wiki',
        'wall',
        1,
        'first',
        status='proved',
        tier=0,
        lean='Collatz.L1.claim',
    )
    write_claim(
        tmp_path / 'wiki',
        'wall',
        2,
        'second',
        status='proved',
        tier=0,
        lean='Collatz.L2.claim',
        depends_on=page_deps or None,
    )
    write_views(tmp_path / 'wiki')
    # the manifest records both surfaces and L2's kernel dependencies
    (tmp_path / 'lean').mkdir()
    (tmp_path / 'lean' / 'Manifest.json').write_text(
        json.dumps(
            {
                'declarations': [
                    f'Collatz.L{claim_id}.{leaf}'
                    for claim_id in (1, 2)
                    for leaf in ('statement', 'claim')
                ],
                'claims': [
                    {'id': 'L1', 'compiler': [], 'depends': []},
                    {'id': 'L2', 'compiler': [], 'depends': manifest_deps},
                ],
            }
        ),
        encoding='utf-8',
    )
    # undisclosed dependencies are findings on the claim page
    report = lint_references(tmp_path)
    if issue is None:
        assert report.clean is True, report.issues
    else:
        assert any(
            issue in found and 'L2_second' in found for found in report.issues
        ), report.issues


@pytest.mark.parametrize(
    ('status', 'lean', 'declared', 'issue', 'note'),
    [
        # the open shell pattern: a statement-only surface with its pin
        ('open', 'Collatz.L1.statement', ['statement'], None, None),
        # a proof may land ahead of promotion: advisory note, not a finding
        (
            'open',
            'Collatz.L1.statement',
            ['statement', 'claim'],
            None,
            'proven in Lean while status is open',
        ),
        # proved and refuted claims surface their strongest declaration
        ('proved', 'Collatz.L1.claim', ['statement', 'claim'], None, None),
        (
            'refuted',
            'Collatz.L1.refutation',
            ['statement', 'refutation'],
            None,
            None,
        ),
        # the statement declaration anchors every surfaced claim
        ('proved', 'Collatz.L1.claim', ['claim'], 'lacks its statement', None),
        # the wiki status must warrant what the manifest declares
        (
            'proved',
            'Collatz.L1.claim',
            ['statement', 'claim', 'refutation'],
            'declares both claim and refutation',
            None,
        ),
        (
            'open',
            'Collatz.L1.statement',
            ['statement', 'refutation'],
            "status is 'open' (expected refuted)",
            None,
        ),
        (
            'refuted',
            'Collatz.L1.statement',
            ['statement'],
            'status refuted but no refutation declaration',
            None,
        ),
        (
            'proved',
            'Collatz.L1.statement',
            ['statement'],
            'status proved but no claim declaration',
            None,
        ),
        # a surfaced claim must pin one of its own declared names
        ('open', None, ['statement'], 'carries no lean declaration', None),
        (
            'open',
            'Collatz.L1.claim',
            ['statement'],
            "does not name one of the claim's own declarations",
            None,
        ),
    ],
)
def test_manifest_surface_joins_coherently_with_claim_status(
    tmp_path: pathlib.Path,
    status: str,
    lean: str | None,
    declared: list[str],
    issue: str | None,
    note: str | None,
) -> None:
    """Test that surfaced claims must exist, pin, and match their status."""
    # build one claim, its current ledger, and the declared manifest surface
    tier = None if status == 'open' else 0
    write_claim(
        tmp_path / 'wiki', 'wall', 1, 'first', status=status, tier=tier, lean=lean
    )
    write_views(tmp_path / 'wiki')
    (tmp_path / 'lean').mkdir()
    names = [f'Collatz.L1.{leaf}' for leaf in declared]
    row = {'id': 'L1', 'compiler': [], 'depends': []}
    (tmp_path / 'lean' / 'Manifest.json').write_text(
        json.dumps({'declarations': names, 'claims': [row]}), encoding='utf-8'
    )
    # coherent surfaces lint clean; incoherent ones name the offense
    report = lint_references(tmp_path)
    if issue is None:
        assert report.clean is True, report.issues
    else:
        assert any(issue in found for found in report.issues), report.issues
    if note is None:
        assert [n for n in report.notes if 'machine-local' not in n] == []
    else:
        assert any(note in found for found in report.notes), report.notes


@pytest.mark.parametrize(
    ('assumes', 'row', 'issue'),
    [
        # a compiler-assumed proof and its row's compiler axioms lint clean
        ('compiler', {'compiler': [compiler_axiom(1, 'claim')]}, None),
        # the row's compiler axioms require the card's key
        (
            None,
            {'compiler': [compiler_axiom(1, 'claim')]},
            'manifest records compiler axioms for L1 but the card lacks assumes:'
            ' compiler',
        ),
        # the key requires the row's compiler axioms: an empty list is the
        # finding on the card
        (
            'compiler',
            {'compiler': []},
            'assumes: compiler but lean/Manifest.json records no compiler axiom for L1',
        ),
        # an absent field and an absent row are malformed-manifest findings,
        # never an empty list
        (
            'compiler',
            {},
            'lean/Manifest.json:1: claim row L1: compiler must be a list of axiom'
            ' records',
        ),
        (
            'compiler',
            None,
            (
                "lean/Manifest.json:1: declaration 'Collatz.L1.claim' has no claim row",
                "lean/Manifest.json:1: declaration 'Collatz.L1.statement' has no"
                ' claim row',
            ),
        ),
        # a kernel-only corpus lints clean with an empty list; no field is
        # malformed
        (None, {'compiler': []}, None),
        (
            None,
            {},
            'lean/Manifest.json:1: claim row L1: compiler must be a list of axiom'
            ' records',
        ),
        # a present value of another shape is a manifest finding, whatever
        # the card says
        (
            'compiler',
            {'compiler': [compiler_axiom(1, 'claim')['axiom']]},
            'lean/Manifest.json:1: claim row L1: compiler must be a list of axiom'
            ' records',
        ),
        (
            None,
            {'compiler': None},
            'lean/Manifest.json:1: claim row L1: compiler must be a list of axiom'
            ' records',
        ),
        # a row without its depends key is malformed, never read as no depends
        (
            None,
            {'compiler': [], 'depends': _MISSING},
            'lean/Manifest.json:1: claim row L1: depends must be a list of claim ids',
        ),
    ],
    ids=[
        'compiler-row-with-assumes',
        'compiler-row-without-assumes',
        'assumes-with-empty-list',
        'assumes-without-compiler-field',
        'assumes-without-manifest-row',
        'empty-list-without-assumes',
        'missing-field-without-assumes',
        'malformed-compiler-list',
        'null-compiler-list',
        'depends-key-missing',
    ],
)
def test_manifest_compiler_axioms_and_the_card_key_require_each_other(
    tmp_path: pathlib.Path,
    assumes: str | None,
    row: dict[str, object] | None,
    issue: str | tuple[str, ...] | None,
) -> None:
    """Test the two-way join between a row's compiler list and assumes: compiler."""
    # one proved tier-2 claim pinned to its manifested claim declaration
    write_claim(
        tmp_path / 'wiki',
        'wall',
        1,
        'first',
        status='proved',
        tier=2,
        assumes=assumes,
        lean='Collatz.L1.claim',
    )
    write_views(tmp_path / 'wiki')
    fields = {} if row is None else {'id': 'L1', 'depends': [], **row}
    rows = (
        [] if row is None else [{k: v for k, v in fields.items() if v is not _MISSING}]
    )
    write_manifest(tmp_path, ['Collatz.L1.statement', 'Collatz.L1.claim'], *rows)
    # the card and the row agree, or the findings name the card or the manifest
    report = lint_references(tmp_path)
    if issue is None:
        assert report.clean is True, report.issues
    elif isinstance(issue, tuple):
        assert report.issues == issue
    elif issue.startswith('lean/'):
        assert report.issues == (issue,)
    else:
        assert report.issues == (f'wiki/theory/wall/L1_first/_index.md:1: {issue}',)


@pytest.mark.parametrize(
    ('status', 'tier', 'role', 'note'),
    [
        # the sanctioned Lean-ahead intermediate carries the key with its note
        ('open', None, 'claim', 'proven in Lean while status is open'),
        # author-recorded and audited compiler proofs carry the same key
        ('proved', 0, 'claim', None),
        ('proved', 2, 'claim', None),
        ('refuted', 0, 'refutation', None),
        ('refuted', 2, 'refutation', None),
    ],
)
def test_compiler_assumption_is_independent_of_tier_and_status(
    tmp_path: pathlib.Path,
    status: str,
    tier: int | None,
    role: str,
    note: str | None,
) -> None:
    """Test that a keyed card and its compiler axiom lint clean at every tier."""
    # one claim pinned to its own proof declaration, whose row lists the axiom
    write_claim(
        tmp_path / 'wiki',
        'wall',
        1,
        'first',
        status=status,
        tier=tier,
        assumes='compiler',
        lean=f'Collatz.L1.{role}',
    )
    write_views(tmp_path / 'wiki')
    write_manifest(
        tmp_path,
        ['Collatz.L1.statement', f'Collatz.L1.{role}'],
        {'id': 'L1', 'compiler': [compiler_axiom(1, role)], 'depends': []},
    )
    # clean at every tier; only the Lean-ahead intermediate adds its note
    report = lint_references(tmp_path)
    assert report.clean is True, report.issues
    if note is None:
        assert [n for n in report.notes if 'machine-local' not in n] == []
    else:
        assert any(note in found for found in report.notes), report.notes


def _init_git(root: pathlib.Path) -> None:
    """Initialize a git checkout at ``root`` with everything tracked."""
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')


def test_machine_local_references_are_findings_in_tracked_files(
    repo: pathlib.Path,
) -> None:
    """Test that the convention-8 sweep flags tracked machine-local text."""
    home = '/Use' + 'rs/someone/plasma/collatz'
    temp = '/priv' + 'ate/tmp/scratch.json'
    write_page(
        repo / 'wiki' / 'theory' / 'wall' / 'L1_first' / 'notes.md',
        '# notes',
        '',
        f'The driver ran from `{home}`',
        f'with scratch at {temp}.',
    )
    # unmasked: a code fence hides nothing from this sweep
    (repo / 'wiki' / 'theory' / 'wall' / 'L1_first' / 'driver.py').write_text(
        f'WT = "{home}"\n', encoding='utf-8'
    )
    # a path inside an http or https URL is the web server's, not this
    # machine's; a file URL and an absolute image target stay machine-local
    web_home = 'http://home.example.org/ho' + 'me/someone/aliquot'
    web_users = 'https://example.org/data/Use' + 'rs/list'
    write_page(
        repo / 'library' / 'cites.md',
        '# cites',
        '',
        f'Tables at {web_home} and {web_users}.',
    )
    printed = '/ho' + 'me/finn/traps.png'
    source = (
        repo
        / 'library'
        / 'lidbetter_2023_improved_bound_gerver_ramsey_collinearity_problem'
    )
    write_page(
        source / 'printed.md',
        '# printed',
        '',
        f'`DrawTrapezoids double 343 {printed} --recursive`.',
        f'Saved from {home}/traps.png.',
    )
    write_page(
        repo / 'library' / 'elsewhere.md', '# elsewhere', '', f'Run with {printed}.'
    )
    write_page(
        repo / 'library' / 'local.md',
        '# local',
        '',
        f'Opened as file://{home}/paper.pdf.',
        f'![figure]({home}/figure.png)',
    )
    _init_git(repo)
    report = lint_references(repo)
    findings = [i for i in report.issues if 'machine-local' in i or 'cross-world' in i]
    assert any('notes.md:3' in f and 'home path' in f for f in findings)
    assert any('notes.md:4' in f and 'temp path' in f for f in findings)
    assert any('driver.py:1' in f and 'home path' in f for f in findings)
    assert not any('cites.md' in f for f in findings)
    assert any('local.md:3' in f and 'home path' in f for f in findings)
    assert any('local.md:4' in f and 'home path' in f for f in findings)
    # a registered path a source prints passes in that source's folder only,
    # and any other machine-local path in its files is still a finding
    assert not any('printed.md:3' in f for f in findings)
    assert any('printed.md:4' in f and 'home path' in f for f in findings)
    assert any('elsewhere.md:3' in f and 'home path' in f for f in findings)


def test_unstaged_moves_and_new_pages_are_checked(repo: pathlib.Path) -> None:
    """New destinations are checked while ignored scratch and deletions are not."""
    _init_git(repo)
    original = repo / 'docs' / 'anatomy.md'
    moved = repo / 'docs' / 'conventions.md'
    original.rename(moved)
    local = '/Use' + 'rs/someone/project'
    write_page(repo / 'scripts' / 'new.md', '# Helper', '', f'Read `{local}`.')
    write_page(repo / 'docs' / 'guide.md', '# Guide', '', 'See [absent](absent.md).')
    # the scratch folders of the repository root and of the mathematics root
    ignored = '\n'.join(('tmp/', '/'.join((MATH_DIR, 'tmp', '')), ''))
    (repo / '.gitignore').write_text(ignored, encoding='utf-8')
    write_page(repo / 'tmp' / 'notes.md', '# Scratch', '', '[bad](absent.md)', local)
    report = lint_references(repo)
    assert any('scripts/new.md:3: machine-local home path' in i for i in report.issues)
    assert any('docs/guide.md:3: broken reference' in i for i in report.issues)
    assert any(
        'broken reference' in i and 'docs/anatomy.md' in i for i in report.issues
    )
    assert not any('tmp/notes.md' in i for i in report.issues)


def test_machine_local_sweep_exempts_worktrees_but_sweeps_guides(
    repo: pathlib.Path,
) -> None:
    """Test that the worktrees tree is exempt, with the note said, and the guides are not."""
    checkout = '.work' + 'trees/other/docs/state.md'
    write_page(
        repo / 'docs' / 'operation.md',
        '# chart',
        '',
        f'The checkout rides {checkout}.',
    )
    tree = repo / '.worktrees' / 'main' / 'NODE.md'
    tree.parent.mkdir(parents=True)
    tree.write_text(f'seed at {checkout}\n', encoding='utf-8')
    _init_git(repo)
    report = lint_references(repo)
    assert any('operation.md:3' in i and 'cross-world' in i for i in report.issues)
    assert not any('NODE.md' in i for i in report.issues)
    assert any('machine-local sweep exempts' in n for n in report.notes)


def test_generic_runtime_roots_are_portable_documentation(repo: pathlib.Path) -> None:
    """Bare runtime roots and parameterized paths pass the sweep."""
    write_page(
        repo / 'docs' / 'runtime.md',
        '# Runtime paths',
        '',
        'The runtime root is `.worktrees/`.',
        'A recipe can use `.worktrees/<branch>`.',
    )
    _init_git(repo)
    report = lint_references(repo)
    assert report.clean, report.issues


@pytest.mark.parametrize('block', [False, True], ids=['inline', 'block'])
def test_depends_on_ids_must_name_existing_claims(
    repo: pathlib.Path, block: bool
) -> None:
    """Test that a depends_on edge naming no existing claim is a finding.

    The dangling id comes first, so a reader that drops a block list's
    first row cannot pass.
    """
    write_claim(
        repo / 'wiki',
        'wall',
        2,
        'second',
        depends_on=['L999', 'L1'],
        depends_on_block=block,
    )
    write_views(repo / 'wiki')
    report = lint_references(repo)
    assert any(
        'depends_on names no existing claim (L999)' in issue for issue in report.issues
    ), report.issues
    assert not any('(L1)' in issue for issue in report.issues)


def test_cited_standings_must_agree_with_the_ledger(repo: pathlib.Path) -> None:
    """A research page's stated tier or status of a cited claim is the ledger's; a refuted claim is no warrant."""
    write_claim(repo / 'wiki', 'wall', 2, 'second', status='proved', tier=1)
    write_claim(repo / 'wiki', 'wall', 3, 'third', status='refuted', tier=0)
    write_claim(
        repo / 'wiki', 'wall', 4, 'fourth', status='proved', standing='stale', tier=1
    )
    write_views(repo / 'wiki')
    lead = repo / 'wiki' / 'research' / 'wall' / 'x_l2' / 'leads' / 'y' / '_index.md'
    write_page(
        lead,
        '---',
        'name: research/wall/x_l2/leads/y',
        'desc: A lead.',
        '---',
        '',
        '# y',
        '',
        '***',
        '',
        '[[theory/wall/L2_second/_index|L2]] (tier 0) gives the bound, and L2(c)',
        '(proved, tier 0, read live) too.',
        '',
        'L2 is refuted. By L3 the window closes; L3 gives the rest. L4, the',
        'package, stands at tier 1 on the live ledger; L4 (stale, tier 1) is fine.',
        '',
        'Should L2 later read tier 0, the grade lapses. L3 was refuted on',
        '2026-01-01, and L2 (tier 1) stands. No step from L3 is used here.',
        '',
        '```',
        'L2 (tier 0) in a code block never counts.',
        '```',
    )
    # frozen records: a refutation record and the refuted claim's own proof
    write_page(
        repo / 'wiki' / 'theory' / 'wall' / 'L2_second' / '_refutation.md',
        '# record',
        '',
        'L2 (tier 0) at the time of the record.',
    )
    write_page(
        repo / 'wiki' / 'theory' / 'wall' / 'L3_third' / '_proof.md',
        '# proof',
        '',
        'By L2 (tier 0) the chain closes.',
    )
    report = lint_references(repo)
    cited = sorted(issue for issue in report.issues if ' cited ' in issue)
    page = 'wiki/research/wall/x_l2/leads/y/_index.md'
    assert cited == [
        f'{page}:10: L2 cited at tier 0; the ledger reads proved, tier 1',
        f'{page}:10: L2 cited at tier 0; the ledger reads proved, tier 1',
        f'{page}:13: L2 cited as refuted; the ledger reads proved, tier 1',
        f'{page}:13: L3 cited as a warrant; the ledger reads refuted',
        f'{page}:13: L3 cited as a warrant; the ledger reads refuted',
        f'{page}:13: L4 cited at tier 1 without its stale mark; the ledger reads'
        ' proved (stale), tier 1',
    ]


@pytest.mark.parametrize(
    ('sentence', 'expected'),
    [
        (
            'L2 and L4 are both rows tier 0.',
            [
                'L2 cited at tier 0; the ledger reads proved, tier 1',
                'L4 cited at tier 0; the ledger reads proved (stale), tier 1',
            ],
        ),
        (
            'L2 and L4 are both rows tier 1.',
            [
                'L4 cited at tier 1 without its stale mark; the ledger reads'
                ' proved (stale), tier 1',
            ],
        ),
        ('The stale L4 and L2 are both rows tier 1.', []),
    ],
    ids=['wrong-tier', 'stale-without-mark', 'stale-marked'],
)
def test_a_list_of_cited_claims_must_agree_with_the_ledger(
    repo: pathlib.Path, sentence: str, expected: list[str]
) -> None:
    """A list citation (``L2 and L4 are both rows tier 1``) writes each row's ledger standing."""
    write_claim(repo / 'wiki', 'wall', 2, 'second', status='proved', tier=1)
    write_claim(
        repo / 'wiki', 'wall', 4, 'fourth', status='proved', standing='stale', tier=1
    )
    write_views(repo / 'wiki')
    lead = repo / 'wiki' / 'research' / 'wall' / 'x_l2' / 'leads' / 'y' / '_index.md'
    write_page(
        lead,
        '---',
        'name: research/wall/x_l2/leads/y',
        'desc: A lead.',
        '---',
        '',
        '# y',
        '',
        '***',
        '',
        sentence,
    )
    report = lint_references(repo)
    cited = sorted(issue for issue in report.issues if ' cited ' in issue)
    page = 'wiki/research/wall/x_l2/leads/y/_index.md'
    assert cited == [f'{page}:10: {message}' for message in expected]


@pytest.mark.parametrize(
    ('sentence', 'flagged'),
    [
        ('No unbounded selector, new source class, P5, or L2 is proved.', False),
        ('No equivalence to the unbounded selector or full L2 is proved.', False),
        ('Here neither converse from L2 is proved.', False),
        ('No further hypothesis is needed: L2 is proved.', True),
        ('No further hypothesis is needed, and L2 is proved.', True),
        ('Without further hypothesis, L2 is proved.', True),
        ('L2 is proved, not refuted.', True),
        ('No further hypothesis is needed and L2 is proved.', True),
        ('This does not need L5 and L2 is proved.', True),
        ('Nothing else is required, L2 is proved.', True),
    ],
    ids=[
        'negated-list',
        'negated-phrase',
        'neither',
        'negation-before-colon',
        'negation-before-and',
        'without-is-not-a-negation-of-the-subject',
        'negation-after-the-citation',
        'verb-between-negation-and-claim',
        'negated-verb-before-another-clause',
        'comma-splice',
    ],
)
def test_a_status_citation_negated_in_its_own_clause_is_not_live(
    repo: pathlib.Path, sentence: str, flagged: bool
) -> None:
    """A negation denies a cited status only when the claim sits inside the negated phrase."""
    write_claim(repo / 'wiki', 'wall', 2, 'second', status='open')
    write_views(repo / 'wiki')
    lead = repo / 'wiki' / 'research' / 'wall' / 'x_l2' / 'leads' / 'y' / '_index.md'
    write_page(
        lead,
        '---',
        'name: research/wall/x_l2/leads/y',
        'desc: A lead.',
        '---',
        '',
        '# y',
        '',
        '***',
        '',
        sentence,
    )
    report = lint_references(repo)
    cited = [issue for issue in report.issues if ' cited ' in issue]
    page = 'wiki/research/wall/x_l2/leads/y/_index.md'
    expected = [f'{page}:10: L2 cited as proved; the ledger reads open']
    assert cited == (expected if flagged else [])


def test_retired_conventions_paths_are_findings_outside_listed_records(
    repo: pathlib.Path,
) -> None:
    """Test the swap guard: a retired path counts in a page and a new record, not in kept history."""
    # the retired paths and the kept names, spelled from parts so the swap's
    # map and the guard's own sweep leave this file alone
    retired = 'wiki' + '/anatomy.md'
    nodes = 'wiki' + '/nodes/verify.md'
    folder = 'wiki' + '/nodes/'
    index = 'wiki' + '/_index.md'
    bare = 'wiki' + '/'
    climb = '../' + 'wiki' + '/verification'
    linked = f'{climb}.md'
    claim = repo / MATH_DIR / 'theory' / 'wall' / 'L1_first'
    # a page mentions one in prose, one in a code span, and the retired folder
    write_page(
        claim / 'notes.md',
        '# notes',
        '',
        f'The law was {retired} before the swap;',
        f'the records cite `{retired}` "Tiers" and `{nodes}`.',
    )
    # a library page reaches a retired page by a wikilink ending at the stem,
    # at its label, at its fragment, at its escaped label in a table cell and
    # with its extension; the mathematics folder behind the same climb is not one
    write_page(
        repo / 'library' / 'paper' / 'digest.md',
        '# digest',
        '',
        f'See [[{climb}]] and [[{climb}|the law]] "Tiers"; the frontier',
        f'is [[../{MATH_DIR}/research/frontiers]].',
        f'The fragment [[{climb}#Tiers]] and the cell | [[{climb}\\|the law]] |',
        f'and the page [[{climb}.md]] name it too.',
    )
    # a guide reaches one by an inline link; the mathematics index is not one
    write_page(
        repo / 'docs' / 'guide.md',
        '# guide',
        '',
        f'See [the law]({linked}) and [the index](../{MATH_DIR}/_index.md).',
    )
    # a listed record and two retained copies keep the old paths as history;
    # a record the list does not name is swept like any page
    listed = 'theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/report.md'
    verify = claim / 'evidence' / 'verify'
    write_page(repo / MATH_DIR / listed, '# Report', '', f'Examined `{retired}`.')
    write_page(verify / 'review.md', '# Review', '', f'Examined `{retired}`.')
    write_page(verify / 'assets' / 'subject' / 'page.md', f'See `{retired}`.')
    write_page(verify / 'frozen_subject' / 'page.md', f'See `{retired}`.')
    # the dated note's block decodes them; the mathematics index and the
    # bare root are not retired; a URL segment is never in boundary form
    write_page(
        repo / 'docs' / 'verification.md',
        '# verification',
        '',
        '<!-- swap note 2026-10-05 -->',
        f'On 2026-10-05 `{retired}` became `docs/anatomy.md`.',
        '<!-- end swap note -->',
        '',
        f'The index is `{index}` under the bare `{bare}` root;',
        f'see <https://example.org/{retired}> too.',
    )
    write_page(
        repo / 'lean' / 'Notes.lean',
        '-- [Wikipedia](https://en.wikipedia.org/wiki/Collatz_conjecture)',
    )
    report = lint_references(repo)
    findings = [i for i in report.issues if 'retired conventions path' in i]
    guide = 'docs/guide.md'
    digest = 'library/paper/digest.md'
    review = f'{MATH_DIR}/theory/wall/L1_first/evidence/verify/review.md'
    where = f'{MATH_DIR}/theory/wall/L1_first/notes.md'
    moved = '(the conventions moved to docs/ on 2026-10-05)'
    assert findings == [
        f'{guide}:3: retired conventions path {linked!r} {moved}',
        f'{digest}:3: retired conventions path {climb!r} {moved}',
        f'{digest}:3: retired conventions path {climb!r} {moved}',
        f'{digest}:5: retired conventions path {climb!r} {moved}',
        f'{digest}:5: retired conventions path {climb!r} {moved}',
        f"{digest}:6: retired conventions path '{climb}.md' {moved}",
        f'{review}:3: retired conventions path {retired!r} {moved}',
        f'{where}:3: retired conventions path {retired!r} {moved}',
        f'{where}:4: retired conventions path {retired!r} {moved}',
        f'{where}:4: retired conventions path {folder!r} {moved}',
    ], findings


def test_swap_note_markers_belong_to_the_verification_guide_alone(
    repo: pathlib.Path,
) -> None:
    """Test that a marker outside the guide, or an unpaired one in it, is a finding that hides nothing."""
    retired = 'wiki' + '/anatomy.md'
    # another page quotes the markers: both are findings and the path between
    # them is swept
    write_page(
        repo / 'docs' / 'tools.md',
        '# tools',
        '',
        '<!-- swap note 2026-10-05 -->',
        f'`{retired}`',
        '<!-- end swap note -->',
    )
    # the guide's note lacks its end marker: a finding, and the page is swept whole
    write_page(
        repo / 'docs' / 'verification.md',
        '# verification',
        '',
        '<!-- swap note 2026-10-05 -->',
        f'On 2026-10-05 `{retired}` became `docs/anatomy.md`.',
    )
    report = lint_references(repo)
    findings = [
        i for i in report.issues if 'marker' in i or 'retired conventions path' in i
    ]
    outside = 'swap note marker outside docs/verification.md (the markers belong to the dated note alone)'
    moved = '(the conventions moved to docs/ on 2026-10-05)'
    assert findings == [
        f'docs/tools.md:3: {outside}',
        f'docs/tools.md:4: retired conventions path {retired!r} {moved}',
        f'docs/tools.md:5: {outside}',
        'docs/verification.md: the dated note needs exactly one start marker and one end marker, in order',
        f'docs/verification.md:4: retired conventions path {retired!r} {moved}',
    ], findings


def test_reserved_conventions_names_at_the_mathematics_root_are_findings(
    repo: pathlib.Path,
) -> None:
    """Test that a mathematics page or folder taking a retired name is a finding."""
    # the reserved names, spelled from parts (see above)
    page = 'wiki' + '/verification.md'
    folder = 'wiki' + '/nodes/'
    write_page(repo / MATH_DIR / 'verification.md', '# verification')
    write_page(repo / MATH_DIR / 'nodes' / 'verify.md', '# verify')
    report = lint_references(repo)
    reserved = [i for i in report.issues if 'reserved conventions name' in i]
    taken = 'reserved conventions name at the top of the mathematics wiki'
    moved = '(the conventions moved to docs/ on 2026-10-05)'
    assert reserved == [f'{page}: {taken} {moved}', f'{folder}: {taken} {moved}']


@pytest.mark.parametrize('name', ['README.md', 'scripts/README.md'])
def test_inline_markdown_links_are_checked_outside_the_wiki_roots(
    repo: pathlib.Path, name: str
) -> None:
    """Test that a broken inline link is a finding in the root and scripts pages."""
    write_page(repo / name, '# page', '', 'See [missing](no_such_page.md).')
    report = lint_references(repo)
    assert f"{name}:3: broken reference 'no_such_page.md'" in report.issues
