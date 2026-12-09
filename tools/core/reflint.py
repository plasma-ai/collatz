"""Implements the repository reference linter.

Seven surfaces are checked across the repository: every relative path
reference in markdown resolves on disk (including the plain relative
links that cross the ``wiki/`` and ``docs/`` roots), the generated views
(the ledger and the standing table) regenerate to an empty diff, every
``depends_on`` id names an existing claim, the tier or status a research
page writes beside a cited claim id is the ledger's and no refuted claim
is cited as a warrant, the claim surface and ``lean/Manifest.json`` join
coherently when ``lean/`` exists (tier-2 claims name manifest
declarations, manifest claim-surface declarations belong to pinned
claims whose status matches what was declared, every kernel dependency
the manifest records for a claim is disclosed in that claim's
``depends_on`` frontmatter, and a row's compiler axioms and the card's
``assumes: compiler`` require each other), and every non-ignored
working-tree text file is free of machine-local references
(absolute home paths, the private temp root, paths into another
checkout's ``.worktrees/`` tree) -- the convention-8
sweep, unmasked and repository-wide -- and every tracked or non-ignored
untracked text file outside the retained copies and the filed records
listed in this module is free of retired conventions paths, the
thirteen conventions pages and the ``nodes/`` folder named under the
folder that held them before 2026-10-05 (the mathematics root since)
in a plain path, a relative link or a wikilink, with no ``<name>.md``
page and no ``nodes/`` folder at the top of that root taking one of
the names -- the swap guard, unmasked like the convention-8 sweep. A
relative markdown link that climbs above the repository root at any step
is a finding, whatever exists outside the clone. Wikilinks are the wiki
tool's to resolve: the gate's wiki legs fail on a stale one.
Findings are ``path:line: message`` diagnostics (a reserved name is
reported by its path with no line); advisory notes (a skipped manifest
check while ``lean/`` is
absent, a proof landed ahead of its wiki promotion) travel separately.
The markdown surface skips a library canonical -- the ``.md`` at a
held PDF's stem in its ``library/<folder>/``, the paper's own
words in full and never a page.
"""

from __future__ import annotations

import dataclasses
import json
import pathlib
import re

import tools.core.ledger
from tools.constants import (
    CLAIM_INDEX,
    DOCS_DIR,
    LEAN_MANIFEST,
    LEDGER_FILE,
    MATH_DIR,
    STANDING_FILE,
)
from tools.core.files import is_library_canonical, readable_files, repository_files
from tools.typing import PathLike

__all__ = [
    'LintReport',
    'lint_references',
]

#: a retained copy's folder under an evidence tree: the examined text of its
#: own revision, whose references reflect that revision and are not swept
_RETAINED_COPY = re.compile(r'(^|/)evidence/(.+/)?(assets|frozen_subject[^/]*)/')

#: inline markdown link (or image), capturing the target
_LINK_PATTERN = re.compile(r'!?\[[^\]]*\]\(([^()\s]+)(?:\s+"[^"]*")?\)')

#: URL schemes that mark a link as external
_SCHEME_PATTERN = re.compile(r'^[a-z][a-z0-9+.-]*:')

#: the code blanked before the markdown scans: a fence opener indented three
#: spaces at most (the block runs to the closing fence of the same character,
#: at least as long, alone on its line) and an indented code block (a line
#: indented four columns or more, a tab counting as four, after a blank line or
#: at the start of the page, running through indented and blank lines to a line
#: indented less; a list item's continuation indents as far and is prose, so no
#: block opens while a list marker is the last unindented line)
_FENCE_PATTERN = re.compile(r'^ {0,3}(`{3,}|~{3,})')
_LIST_ITEM_PATTERN = re.compile(r' {0,3}(?:[-*+]|\d{1,9}[.)])(?:\s|$)')

#: claim-surface Lean declaration (``Collatz.L<id>.<leaf>``)
_SURFACE_PATTERN = re.compile(r'^Collatz\.L(\d+)\.(statement|claim|refutation)$')

#: the string fields of one manifest compiler-axiom record
_AXIOM_RECORD_KEYS = ('axiom', 'declaration', 'module')

#: generated views at the mathematics root, each with the noun its findings name
_GENERATED_VIEWS = ((LEDGER_FILE, 'ledger'), (STANDING_FILE, 'standing view'))


@dataclasses.dataclass(frozen=True)
class LintReport:
    """Outcome of one reference-lint pass."""

    # blocking findings as path:line: message diagnostics
    issues: tuple[str, ...]
    # advisory notes (skipped checks, disclosures)
    notes: tuple[str, ...]

    @property
    def clean(self: LintReport) -> bool:
        """Return whether the pass found no blocking issue."""
        return not self.issues


def lint_references(root: PathLike) -> LintReport:
    """Lint every reference surface of the repository at ``root``.

    Walks all non-ignored working-tree markdown for relative path references that
    fail to resolve or climb above the root, regenerates the ledger and the
    standing view against ``wiki/`` to verify an empty diff, checks that every
    ``depends_on`` id names an existing claim, checks that the tier or status a
    research page states for a cited claim is the ledger's and that no refuted
    claim is cited as a warrant, cross-checks the claim surface against
    ``lean/Manifest.json`` in both directions -- skipping that check
    with a note while ``lean/`` is absent -- and sweeps every tracked or
    non-ignored untracked text file for machine-local references and,
    outside the retained copies and the listed filed records, for
    retired conventions paths (the thirteen pages and the ``nodes/``
    folder), whose names stay reserved at the top of the mathematics
    root.
    """
    # normalize the root
    root = pathlib.Path(root).expanduser().resolve()
    # sweep the reference surfaces
    issues = []
    notes = []
    issues.extend(_lint_markdown_links(root))
    issues.extend(_lint_generated(root))
    issues.extend(_lint_depends_on(root))
    issues.extend(_lint_cited_standing(root))
    manifest_issues, manifest_notes = _lint_lean_manifest(root)
    issues.extend(manifest_issues)
    notes.extend(manifest_notes)
    machine_issues, machine_notes = _lint_machine_local(root)
    issues.extend(machine_issues)
    notes.extend(machine_notes)
    issues.extend(_lint_retired_paths(root))
    # return the assembled report
    return LintReport(issues=tuple(issues), notes=tuple(notes))


# ------ helper functions


def _lint_markdown_links(root: pathlib.Path) -> list[str]:
    """Check that every relative markdown path reference resolves on disk.

    External schemes, pure anchors, and wikilinks are out of scope
    (wikilinks resolve within one wiki root and are the wiki tool's to
    check); fenced and indented code blocks and inline code spans are
    masked so example links never count. Absolute-path targets are findings --
    intra-repo references must survive clones and worktrees -- and so is
    a target that climbs above the repository root at any step, whatever
    exists outside the clone. A page that is not UTF-8 text is itself a
    finding, its links unchecked.
    """
    # walk every markdown file outside skipped subtrees
    issues = []
    for path in _markdown_files(root):
        relative = path.relative_to(root).as_posix()
        # a page that is not UTF-8 text is a finding in its place, not a command error
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError as e:
            issues.append(f'{relative}:1: not UTF-8 text ({e.reason})')
            continue
        for number, line in enumerate(_mask_code(text).split('\n'), start=1):
            for match in _LINK_PATTERN.finditer(line):
                target = match.group(1)
                # skip external schemes and pure anchors
                if _SCHEME_PATTERN.match(target) or target.startswith('#'):
                    continue
                # flag absolute paths (they cannot survive clones)
                if target.startswith('/'):
                    issues.append(
                        f'{relative}:{number}: absolute path reference {target!r}'
                    )
                    continue
                # flag a climb above the repository root (it breaks in
                # every other clone, whatever exists outside this one)
                anchor = target.split('#', 1)[0]
                if _leaves_root(root, path.parent, anchor):
                    issues.append(
                        f'{relative}:{number}: reference outside the repository'
                        f' {target!r}'
                    )
                    continue
                # resolve the target against the referencing file
                resolved = (path.parent / anchor).resolve()
                if not resolved.exists():
                    issues.append(f'{relative}:{number}: broken reference {target!r}')
    # return the findings
    return issues


def _lint_generated(root: pathlib.Path) -> list[str]:
    """Check that generated files regenerate to an empty diff.

    The generated views are the claim ledger and the standing table:
    when a ``wiki/`` tree exists, its ``lemmas.md`` and
    ``standing.md`` must each exist and match regeneration
    byte-for-byte, reported as missing or stale by name;
    claim-frontmatter problems surface here as per-file findings.
    """
    # a repository without a math tree has no generated views
    math_root = root / MATH_DIR
    if not math_root.is_dir():
        return []
    # regenerate the views, converting scan failures to findings
    try:
        views = tools.core.ledger.generate_views(math_root)
    except ValueError as e:
        return [f'{MATH_DIR}/{line}' for line in f'{e}'.split('\n')]
    # require each on-disk view to match byte-for-byte
    issues = []
    for name, label in _GENERATED_VIEWS:
        path = math_root / name
        where = f'{MATH_DIR}/{name}'
        if not path.is_file():
            issues.append(
                f'{where}:1: missing generated {label} (run `collatz ledger`)'
            )
        elif path.read_bytes() != views[name].encode('utf-8'):
            issues.append(f'{where}:1: stale generated {label} (run `collatz ledger`)')
    # return the findings
    return issues


def _lint_depends_on(root: pathlib.Path) -> list[str]:
    """Check that every ``depends_on`` id names an existing claim.

    The frontmatter graph is an index into the corpus: an edge naming
    a claim that does not exist books exposure against nothing and is
    unreachable by any blast-radius sweep. Scan failures are the
    ledger check's to report, never doubled here.
    """
    # a repository without a math tree has no dependency graph
    math_root = root / MATH_DIR
    if not math_root.is_dir():
        return []
    # scan the claims (scan failures already surface via the ledger check)
    try:
        claims = tools.core.ledger.scan_claims(math_root)
    except (ValueError, FileNotFoundError):
        return []
    # every declared edge resolves to an existing claim id
    ids = {f'L{claim.id}' for claim in claims}
    issues = []
    for claim in claims:
        for dep in claim.depends_on:
            if dep not in ids:
                issues.append(
                    f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1: depends_on'
                    f' names no existing claim ({dep})'
                )
    # return the findings
    return issues


def _lint_cited_standing(root: pathlib.Path) -> list[str]:
    """Check the standing research pages state for the claims they cite.

    A page of the research layer (``research/`` and ``theory/`` under the
    mathematics root) that writes a tier or a status next to a claim id
    must write the ledger's: ``L21 (tier 0)`` where the ledger reads tier 1
    is a finding, as is ``L418 is proved`` where the ledger reads refuted,
    and so is a refuted claim cited as a warrant (``by L419``, ``L419
    gives``) in a sentence that does not say it is refuted. Dated,
    conditional and negated sentences are the page's own history and
    hypotheses and are not checked; the generated views, evidence records,
    refutation records and the folders of refuted claims are frozen records
    and are not swept. Scan failures are the ledger check's to report.
    """
    # a repository without a math tree has no ledger to cite
    math_root = root / MATH_DIR
    if not math_root.is_dir():
        return []
    try:
        claims = tools.core.ledger.scan_claims(math_root)
    except (ValueError, FileNotFoundError):
        return []
    ledger = {claim.id: claim for claim in claims}
    refuted_folders = {
        (math_root / claim.path).resolve()
        for claim in claims
        if claim.status == 'refuted'
    }
    issues = []
    for path in _markdown_files(root):
        relative = path.relative_to(root)
        parts = relative.parts
        if (
            len(parts) < 3
            or parts[0] != MATH_DIR
            or parts[1] not in ('research', 'theory')
        ):
            continue
        if 'evidence' in parts or path.name == '_refutation.md':
            continue
        if any(folder in path.resolve().parents for folder in refuted_folders):
            continue
        text = _mask_code(path.read_text(encoding='utf-8', errors='replace'))
        for line, sentence in _sentences(text):
            for message in _standing_mismatches(sentence, ledger):
                issues.append(f'{relative.as_posix()}:{line}: {message}')
    # return the findings
    return issues


def _sentences(text: str) -> list[tuple[int, str]]:
    """Return each sentence of ``text`` with the line its paragraph starts on."""
    sentences = []
    lines = text.split('\n')
    start = None
    buffer: list[str] = []
    for number, line in enumerate([*lines, ''], start=1):
        if line.strip():
            if start is None:
                start = number
            buffer.append(line.strip())
            continue
        if buffer:
            paragraph = _WIKILINK_LABEL.sub(_wikilink_label, ' '.join(buffer))
            for sentence in re.split(r'(?<=[.!?])\s+(?=[A-Z\[*(`])', paragraph):
                sentences.append((start, sentence))
        start = None
        buffer = []
    return sentences


def _wikilink_label(match: re.Match) -> str:
    """Return a wikilink's label, or its target's last segment without one."""
    target, label = match.group(1), match.group(2)
    if label is not None:
        return label
    return target.rstrip('/').rsplit('/', 1)[-1]


def _standing_mismatches(
    sentence: str, ledger: dict[int, tools.core.ledger.Claim]
) -> list[str]:
    """Return the mismatches between a sentence's cited standings and the ledger.

    A citation whose surrounding clause dates, conditions or negates it is the
    page's own history or hypothesis and is not a live citation.
    """
    messages = []
    for match in [
        *_CITED_TIER_PAREN.finditer(sentence),
        *_CITED_TIER_VERB.finditer(sentence),
    ]:
        if _hedged(sentence, match):
            continue
        claim = ledger.get(int(match.group(1)))
        tier = int(match.group(2))
        if claim is None:
            continue
        if claim.tier != tier:
            messages.append(
                f'L{claim.id} cited at tier {tier}; the ledger reads'
                f' {_ledger_standing(claim)}'
            )
        elif claim.standing == 'stale' and not _STALE_WORD.search(
            _clause(sentence, match)
        ):
            messages.append(
                f'L{claim.id} cited at tier {tier} without its stale mark; the ledger'
                f' reads {_ledger_standing(claim)}'
            )
    for match in _CITED_TIER_LIST.finditer(sentence):
        if _hedged(sentence, match):
            continue
        tier = int(match.group(2))
        for cited in re.findall(r'L(\d+)', match.group(1)):
            claim = ledger.get(int(cited))
            if claim is None:
                continue
            if claim.tier != tier:
                messages.append(
                    f'L{claim.id} cited at tier {tier}; the ledger reads'
                    f' {_ledger_standing(claim)}'
                )
            elif claim.standing == 'stale' and not _STALE_WORD.search(
                _clause(sentence, match)
            ):
                messages.append(
                    f'L{claim.id} cited at tier {tier} without its stale mark;'
                    f' the ledger reads {_ledger_standing(claim)}'
                )
    for match in [
        *_CITED_STATUS_PAREN.finditer(sentence),
        *_CITED_STATUS_VERB.finditer(sentence),
    ]:
        if _hedged(sentence, match) or _negated_before(sentence, match):
            continue
        claim = ledger.get(int(match.group(1)))
        word = match.group(2).lower()
        if claim is None:
            continue
        live = claim.status if claim.standing != 'stale' else 'stale'
        if word != claim.status and word != live:
            messages.append(
                f'L{claim.id} cited as {word}; the ledger reads {_ledger_standing(claim)}'
            )
    if not _REFUTATION_WORDS.search(sentence) and not _NEGATED.search(sentence):
        for match in _WARRANT.finditer(sentence):
            if _hedged(sentence, match):
                continue
            claim = ledger.get(int(match.group(1) or match.group(2)))
            if claim is not None and claim.status == 'refuted':
                messages.append(
                    f'L{claim.id} cited as a warrant; the ledger reads refuted'
                )
    return messages


def _hedged(sentence: str, match: re.Match) -> bool:
    """Return whether the clause around ``match`` dates, conditions or negates it."""
    return _SKIPPED_SENTENCE.search(_clause(sentence, match)) is not None


def _negated_before(sentence: str, match: re.Match) -> bool:
    """Return whether a negation before ``match`` in its own clause denies the citation.

    "No selector or L528 is proved" denies the status: the claim sits inside the
    negated phrase. The negation counts only when no verb or auxiliary stands
    between it and the claim, so in "This does not need L5 and L528 is proved"
    it governs another clause; a colon or a comma before a coordinating
    conjunction also ends the scope.
    """
    start = max(
        (m.end() for m in _NEGATION_BREAK.finditer(sentence, 0, match.start())),
        default=0,
    )
    negations = list(_SUBJECT_NEGATION.finditer(sentence, start, match.start()))
    if not negations:
        return False
    between = sentence[negations[-1].end() : match.start()]
    return _VERB_OR_AUXILIARY.search(between) is None


def _clause(sentence: str, match: re.Match) -> str:
    """Return the clause of ``sentence`` holding ``match``: between clause separators."""
    start = max(
        (m.end() for m in _CLAUSE_BREAK.finditer(sentence, 0, match.start())), default=0
    )
    after = _CLAUSE_BREAK.search(sentence, match.end())
    return sentence[start : after.start() if after else len(sentence)]


def _ledger_standing(claim: tools.core.ledger.Claim) -> str:
    """Render a claim's live standing as the ledger prints it."""
    status = claim.status + (' (stale)' if claim.standing == 'stale' else '')
    return f'{status}, tier {claim.tier}' if claim.tier is not None else status


#: a wikilink, whose label is the text a reader sees
_WIKILINK_LABEL = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')
#: a clause ends at a semicolon, a parenthesis or a dash
_CLAUSE_BREAK = re.compile(r'[;()]|\s[\u2014\u2013]\s|\s--\s')
#: the scope of a negation: a clause break, a colon, or a comma before a conjunction
_NEGATION_BREAK = re.compile(
    r'[;:()]|\s[\u2014\u2013]\s|\s--\s|,\s+(?:and|but|while|whereas|yet|so)\b',
    flags=re.I,
)
#: a negation of the claim it precedes (``no``, ``neither``), not ``without``
_SUBJECT_NEGATION = re.compile(
    r'\bno\b|\bnot\b|\bnever\b|\bnone\b|\bnothing\b|\bneither\b|\bnor\b',
    flags=re.I,
)
#: a verb or auxiliary that ends a negated phrase before the claim it would deny
_VERB_OR_AUXILIARY = re.compile(
    r'\b(?:is|are|was|were|be|been|has|have|had|does|do|did|needs?|needed'
    r'|requires?|required|holds?|follows?|remains?)\b',
    flags=re.I,
)
#: the stale mark a stale row's citation carries
_STALE_WORD = re.compile(r'\bstale\b', flags=re.I)
#: a sentence that dates, conditions or negates its statement is not a live citation
_SKIPPED_SENTENCE = re.compile(
    r'\d{4}-\d{2}-\d{2}|\bas of\b|\bformerly\b|\bhad been\b|\buntil\b'
    r'|\blowered\b|\braised\b|\bbefore\b|\bhistor|\bat the time\b|\bthen\b'
    r'|\bwas (?:tier|proved|refuted|open|read)\b|\bread tier\b'
    r'|\bif\b|\bshould\b|\bwould\b|\bunless\b|\blater\b|\blapses?\b'
    r'|\bwere\b|\bwhether\b|\bsuppos|\bhypothetic|\bin case\b',
    flags=re.I,
)
#: ``L21 (tier 0 ...)`` and ``L147(c) (proved, tier 1, ...)``
_CITED_TIER_PAREN = re.compile(
    r'\bL(\d+)(?:\([a-z]\))?\s*\([^()]{0,60}?\btier[ -]?(\d)\b', flags=re.I
)
#: ``L21 and L22 are both rows tier 0``, ``L343(c), L330(a) read tier 0``
_CITED_TIER_LIST = re.compile(
    r'((?:\bL\d+(?:\([a-z]\))?(?:,\s*|\s+and\s+))+L\d+(?:\([a-z]\))?)\s+'
    r'(?:are|stand|read|remain|sit|both)(?:\s+both)?\s+(?:rows?\s+|at\s+)?tier[ -]?(\d)\b',
    flags=re.I,
)
#: ``L585 stands at tier 1``, ``L330(a) reads tier 0``
_CITED_TIER_VERB = re.compile(
    r'\bL(\d+)(?:\([a-z]\))?(?:\'s)?(?:,[^,.;]{0,80},)?(?:\s+\w+){0,3}?\s+(?:stands?|sits?|rests?|is|reads?'
    r'|remains?|now|are)\s+(?:a\s+)?(?:row\s+)?(?:at\s+)?tier[ -]?(\d)\b',
    flags=re.I,
)
#: ``L418 (refuted)``, ``L21 (proved, tier 1)``
_CITED_STATUS_PAREN = re.compile(
    r'\bL(\d+)(?:\([a-z]\))?\s*\([^()]{0,40}?\b(proved|refuted|open|stale)\b'
    r'(?=\s*[,;)]|\s+tier)',
    flags=re.I,
)
#: ``L21 is proved``, ``L418 remains open`` (not ``its relation to L568 remains open``)
_CITED_STATUS_VERB = re.compile(
    r'(?<!\bto )(?<!\bof )(?<!\bwith )(?<!\bon )(?<!\bfor )(?<!\bagainst )'
    r'\bL(\d+)(?:\([a-z]\))?\s+(?:is|stands|reads|remains)\s+(proved|refuted|open|stale)\b'
    r'(?=\s*[,;.)]|\s+tier|\s*$)',
    flags=re.I,
)
#: a claim relied on: ``by L419``, ``rests on L419``, ``L419 gives``
_WARRANT = re.compile(
    r'(?:\bby\b|\bfrom\b|\bvia\b|\brests? on\b|\brel(?:y|ies) on\b|\bconsum(?:e|es|ing)\b'
    r'|\bimport(?:s|ed|ing)?\b|\bus(?:e|es|ing)\b|\bappl(?:y|ies|ying)\b|\bfinanced by\b'
    r'|\bfunded by\b|\bsupplied by\b|\bgiven by\b)\s+(?:the\s+)?L(\d+)\b'
    r'|\bL(\d+)(?:\'s\s+\w+)?\s+(?:gives|supplies|provides|guarantees|ensures|shows|proves'
    r'|yields|delivers|closes|finances|funds)\b',
    flags=re.I,
)
#: the sentence says the claim is refuted or superseded
_REFUTATION_WORDS = re.compile(
    r'refut|re-?scoped|retired|withdrawn|superseded|as written|as stated|former|dead'
    r'|killed|fail|repair|successor|replaced|stale',
    flags=re.I,
)
#: the sentence denies the reliance
_NEGATED = re.compile(
    r'\bno\b|\bnot\b|\bnever\b|\bnone\b|\bnothing\b|\bneither\b|\bwithout\b'
    r'|\bcited bare\b',
    flags=re.I,
)


def _lint_lean_manifest(root: pathlib.Path) -> tuple[list[str], list[str]]:
    """Cross-check the claim surface against the Lean manifest, both directions.

    Every tier-2 claim's ``lean:`` declaration must appear in
    ``lean/Manifest.json``. Every claim-surface declaration in the
    manifest (``Collatz.L<id>.statement`` / ``.claim`` /
    ``.refutation``) must belong to an existing claim whose ``lean:``
    pin names one of its own surfaced declarations, and the surface
    must cohere with the claim's status: a ``statement`` declaration
    anchors every surfaced claim, ``refuted`` and the ``refutation``
    declaration require each other, ``proved`` requires the ``claim``
    declaration, and a ``claim`` declaration while the status is still
    ``open`` is the sanctioned proven-in-Lean intermediate -- an
    advisory note, not a finding. The kernel dependency check: every
    id in a manifest claim row's ``depends`` (the other claims whose
    namespace constants the claim triple's proof closure reaches,
    recorded by ``lake exe audit``) must appear in that claim page's
    ``depends_on`` frontmatter -- the page discloses what the kernel
    proof actually rides on. The compiler assumption: for a surfaced
    claim with a proof role (``claim`` or ``refutation`` declared), a
    nonempty ``compiler`` list in its manifest row (the compiler axioms
    ``native_decide`` minted in the proof, re-evaluated by the audit)
    requires ``assumes: compiler`` on the card, and every card carrying
    the key requires a nonempty list in its row -- a keyed card with no
    row is the same finding. The manifest's shape is checked before the
    join: a claim row whose ``compiler`` or ``depends`` is missing or
    malformed, a manifest without the ``claims`` array, or a surfaced
    declaration without its row is a malformed-manifest finding, and a
    missing ``compiler`` is never read as an empty list. While ``lean/``
    is absent the check is
    skipped with a note -- the linter degrades gracefully on trees
    without a lean project.
    """
    # skip gracefully while the lean corpus is absent
    lean_root = root / 'lean'
    if not lean_root.is_dir():
        return [], ['lean/ absent; manifest cross-check skipped']
    # a lean corpus without its manifest cannot warrant any claim surface
    manifest_path = root / LEAN_MANIFEST
    if not manifest_path.is_file():
        return [
            f'{LEAN_MANIFEST}:1: missing manifest (run `lake exe audit --emit`)'
        ], []
    # read the declared names and each row's compiler axioms
    try:
        declarations = _manifest_declarations(manifest_path)
    except ValueError as e:
        return [f'{LEAN_MANIFEST}:1: {e}'], []
    compiler, depends_by_id, malformed = _manifest_rows(manifest_path, declarations)
    if malformed:
        return malformed, []
    # scan the claims (scan failures already surface via the ledger check)
    math_root = root / MATH_DIR
    try:
        claims = tools.core.ledger.scan_claims(math_root)
    except (ValueError, FileNotFoundError):
        return [], []
    # forward: every tier-2 claim's declaration appears in the manifest, and
    # every compiler assumption has compiler axioms in its row
    issues = []
    notes = []
    by_id = {claim.id: claim for claim in claims}
    for claim in claims:
        if claim.tier == 2 and claim.lean not in declarations:
            issues.append(
                f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1: lean declaration'
                f' {claim.lean!r} not in {LEAN_MANIFEST}'
            )
        if claim.assumes is not None and not compiler.get(claim.id):
            issues.append(
                f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1: assumes: compiler but'
                f' {LEAN_MANIFEST} records no compiler axiom for L{claim.id}'
            )
    # group the manifest's claim-surface declarations by claim id
    surfaced = {}
    for name in sorted(declarations):
        match = _SURFACE_PATTERN.match(name)
        if match:
            surfaced.setdefault(int(match.group(1)), set()).add(match.group(2))
    # backward: every surfaced claim exists, is pinned, and coheres by status
    for claim_id in sorted(surfaced):
        leaves = surfaced[claim_id]
        claim = by_id.get(claim_id)
        if claim is None:
            for leaf in sorted(leaves):
                name = f'Collatz.L{claim_id}.{leaf}'
                issues.append(
                    f'{LEAN_MANIFEST}:1: declaration {name!r} has no claim'
                    f' L{claim_id} in {MATH_DIR}/'
                )
            continue
        where = f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1'
        # lean:-match: the pin names one of the claim's surfaced declarations
        pin = _SURFACE_PATTERN.match(claim.lean or '')
        if not claim.lean:
            issues.append(
                f'{where}: claim surfaces in {LEAN_MANIFEST} but carries'
                f' no lean declaration'
            )
        elif (
            claim.lean not in declarations
            or pin is None
            or int(pin.group(1)) != claim.id
        ):
            issues.append(
                f'{where}: lean declaration {claim.lean!r} does not name one'
                f" of the claim's own declarations in {LEAN_MANIFEST}"
            )
        # the statement declaration anchors every surfaced claim
        if 'statement' not in leaves:
            issues.append(
                f'{LEAN_MANIFEST}:1: claim surface for L{claim_id} lacks its'
                f' statement declaration'
            )
        # status coherence: the declared surface matches the claim lifecycle
        if 'claim' in leaves and 'refutation' in leaves:
            issues.append(
                f'{LEAN_MANIFEST}:1: L{claim_id} declares both claim and refutation'
            )
        if 'refutation' in leaves and claim.status != 'refuted':
            issues.append(
                f'{where}: refutation declared in {LEAN_MANIFEST} but status'
                f' is {claim.status!r} (expected refuted)'
            )
        if claim.status == 'refuted' and 'refutation' not in leaves:
            issues.append(
                f'{where}: status refuted but no refutation declaration in'
                f' {LEAN_MANIFEST}'
            )
        if claim.status == 'proved' and 'claim' not in leaves:
            issues.append(
                f'{where}: status proved but no claim declaration in {LEAN_MANIFEST}'
            )
        # the compiler assumption: a proof role whose row lists compiler
        # axioms needs the card's key
        if (
            compiler.get(claim_id)
            and leaves & {'claim', 'refutation'}
            and claim.assumes is None
        ):
            issues.append(
                f'{where}: manifest records compiler axioms for L{claim_id} but the'
                f' card lacks assumes: compiler'
            )
        if 'claim' in leaves and claim.status == 'open':
            notes.append(
                f'{MATH_DIR}/{claim.path}: proven in Lean while status is'
                f' open (wiki promotion pending)'
            )
    # kernel dependency disclosure: every manifest depends id is on the page
    for claim_id, depends in sorted(depends_by_id.items()):
        claim = by_id.get(claim_id)
        if claim is None:
            continue  # the backward check already flags the orphan surface
        where = f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1'
        for dep in depends:
            if dep not in claim.depends_on:
                issues.append(
                    f'{where}: kernel dependency {dep} (per {LEAN_MANIFEST})'
                    f' missing from depends_on'
                )
    return issues, notes


#: an http or https URL: a path inside one is the web server's, never this
#: machine's, while a file URL, a bare path or an image target stays local
_WEB_URL = re.compile(r'https?://[^\s<>()\[\]"\'`]+')

#: a machine-local path that a held source prints in its own text, kept as
#: printed by its transcription and its sidecars: the source's folder and the
#: printed string, which passes only in files under that folder (the converter
#: names some of them by content hash); any other match there is a finding
_PRINTED_LOCAL_PATHS = (
    (
        'library/adiceam_nesharim_lunnon_2021_t_adic_littlewood/',
        '/Users' + '/fred/temp/dragon_codes.dat',
    ),
    (
        'library/adiceam_nesharim_lunnon_2021_t_adic_littlewood/',
        '/Users' + '/fred/temp/dragon_infls.dat',
    ),
    (
        'library/lidbetter_2023_improved_bound_gerver_ramsey_collinearity_problem/',
        '/home' + '/finn/traps.png',
    ),
    (
        'library/robertson_2023_number_walls_pt_adic_littlewood/',
        'C:/Users' + '/steve/Documents/4H project',
    ),
)

#: convention-8 patterns: machine-local homes and cross-world worktree paths.
#: Each source is written so it never matches its own text (bracketed
#: slashes), keeping this module clean under its own sweep.
_MACHINE_LOCAL_PATTERNS = (
    ('machine-local home path', re.compile(r'[/]Users[/]')),
    ('machine-local home path', re.compile(r'[/]home[/][a-z]')),
    ('machine-local temp path', re.compile(r'[/]private[/]tmp')),
    # Bare runtime roots and placeholder recipes are portable documentation;
    # a named checkout points at a particular private working tree.
    ('cross-world worktree path', re.compile(r'\.worktrees[/][A-Za-z0-9_-]+')),
)

#: tracked path prefixes exempt from the convention-8 sweep: the named
#: checkouts themselves (private runtime content on local branches)
# (prefixes assembled so this module never matches its own sweep)
_MACHINE_LOCAL_EXEMPT = ('.worktrees' + '/',)


def _lint_machine_local(root: pathlib.Path) -> tuple[list[str], list[str]]:
    """Sweep every non-ignored working-tree text file for machine-local references.

    Convention 8: committed content never references other worlds — no
    absolute home paths, no private temp root, no named checkout under
    another checkout's worktrees tree. The sweep is unmasked (code spans and
    fences count, since code and recipes carry paths too) and covers ALL
    tracked and non-ignored untracked files; binary files are sniffed and
    skipped. Ignored scratch stays outside the sweep. Outside a Git checkout
    the machine-local sweep is skipped with a note.
    """
    import subprocess

    try:
        listing = subprocess.run(
            ['git', 'ls-files', '-z'],
            cwd=root,
            capture_output=True,
            text=True,
        )
    except OSError:
        return [], ['git unavailable; machine-local sweep skipped']
    if listing.returncode != 0:
        return [], ['not a git checkout; machine-local sweep skipped']
    issues = []
    notes = []
    for path in repository_files(root):
        name = path.relative_to(root).as_posix()
        if name.startswith(_MACHINE_LOCAL_EXEMPT):
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b'\0' in raw[:8192]:
            continue  # binary
        text = raw.decode('utf-8', errors='replace')
        for number, line in enumerate(text.split('\n'), start=1):
            passed = [url.span() for url in _WEB_URL.finditer(line)] + [
                printed.span()
                for folder, text in _PRINTED_LOCAL_PATHS
                if name.startswith(folder)
                for printed in re.finditer(re.escape(text), line)
            ]
            for label, pattern in _MACHINE_LOCAL_PATTERNS:
                match = next(
                    (
                        found
                        for found in pattern.finditer(line)
                        if not any(
                            start <= found.start() < end for start, end in passed
                        )
                    ),
                    None,
                )
                if match:
                    issues.append(f'{name}:{number}: {label} {match.group(0)!r}')
                    break
    notes.append(
        'machine-local sweep exempts the .worktrees/ tree (private runtime state)'
    )
    return issues, notes


#: the folder name the conventions pages left on 2026-10-05, now the
#: mathematics root (spelled from parts so no retired path sits in this
#: module's text, under its own sweep or a future rename pass)
_RETIRED_ROOT = 'wiki'

#: the stems of the thirteen conventions pages retired from under that root
_RETIRED_PAGES = (
    'anatomy',
    'approach_vetting',
    'compiler_trust',
    'evidence',
    'integration_gate',
    'lean_authoring',
    'lean_wall_layout',
    'lean_wall_windows',
    'math_authoring',
    'research',
    'tools',
    'verification',
    'weaving',
)

#: the folders retired from under that root (the node pages went earlier)
_RETIRED_FOLDERS = ('nodes',)

#: a retired conventions path, in three forms: the old root in boundary form
#: (not preceded by a path or word character, so URL segments and historical
#: ``<repo>/``-prefixed paths never match), bare or behind a ``../`` climb,
#: then a retired page ended by its ``.md`` or a retired folder ended by its
#: slash; or a wikilink whose extensionless target is a retired page, ending
#: right after the stem, at its label (escaped in a table cell) or at its
#: fragment -- a longer target is a folder path of the mathematics root
_RETIRED_PATTERN = re.compile(
    r'(?<![A-Za-z0-9_./-])(?P<path>(?:\.\./)*'
    + re.escape(_RETIRED_ROOT)
    + r'/(?:(?:'
    + '|'.join(map(re.escape, _RETIRED_PAGES))
    + r')\.md(?![A-Za-z0-9_])|(?:'
    + '|'.join(map(re.escape, _RETIRED_FOLDERS))
    + r')/))'
    + r'|\[\[(?P<link>(?:\.\./)*'
    + re.escape(_RETIRED_ROOT)
    + r'/(?:'
    + '|'.join(map(re.escape, _RETIRED_PAGES))
    + r'))(?=\]\]|\\?\||#)'
)

#: the filed records that kept a retired path as history at the swap, under
#: their rule (a path that resolved at the base changed; bare mentions,
#: quoted commands and the retired node pages' names stayed), listed by path:
#: every other record, a record filed later among them, is swept
_RECORDS_KEEPING_RETIRED_PATHS = frozenset(
    (
        'wiki/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope_report.md',
        'wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/report.md',
        'wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/verify/report.md',
        'wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/barrier_unification/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope_report.md',
        'wiki/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope_report.md',
        'wiki/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope_report.md',
        'wiki/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/surface_attack.py',
        'wiki/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope_report.md',
        'wiki/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/report.md',
        'wiki/theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope_report.md',
        'wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/_index.md',
        'wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/author_node_grade.md',
        'wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/pre_repair_report.md',
        'wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/read_set_ruling.md',
        'wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/report.md',
        'wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/_index.md',
        'wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/grade.md',
        'wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/read_set_ruling.md',
        'wiki/theory/g2_divergence/L393_exact_factorization/evidence/verify/_index.md',
        'wiki/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/audit_record.py',
        'wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report.md',
        'wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/report.txt',
        'wiki/theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/report.txt',
        'wiki/theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/report.txt',
        'wiki/theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/report.txt',
        'wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/second_batch_report.md',
    )
)

#: the page that carries the dated note, whose markers enclose the mapping
#: table and the history it decodes; the markers belong to this page alone
_NOTE_PAGE = f'{DOCS_DIR}/verification.md'
_NOTE_START = '<!-- swap note 2026-10-05 -->'
_NOTE_END = '<!-- end swap note -->'


def _lint_retired_paths(root: pathlib.Path) -> list[str]:
    """Sweep every tracked or non-ignored untracked text file for retired conventions paths.

    On 2026-10-05 the conventions folder became ``docs/`` and the
    mathematics wiki took its old name, so the thirteen conventions
    pages' old paths, and the ``nodes/`` folder under the old name,
    resolve to nothing today and would become false live references the
    day a mathematics page takes one of the names. Any mention of one is
    a finding: text the swap missed, or a later edit that quoted the old
    path. Three forms are swept: the plain boundary-form path, the same
    path behind a ``../`` climb (an inline link or a code span of a page
    in another root), and a wikilink whose extensionless target is a
    retired page, ending at the stem, its label or its fragment -- a
    folder of the mathematics root behind the same climb is not a page
    and never matches. The names are reserved as well: a ``<name>.md``
    page or a ``nodes/`` folder at the top of the mathematics root
    taking one is a finding before any text is read, reported by its
    path with no line (``wiki/research/`` is a folder of the root and
    not a page, so it passes). The sweep is unmasked (records cite pages
    in code spans) and covers every file the convention-8 sweep does,
    with the same worktrees exemption; binary files are sniffed and
    skipped. Three classes keep the old paths by rule and are not swept:
    retained copies, the filed records listed in
    ``_RECORDS_KEEPING_RETIRED_PATHS`` (their history rule at the swap;
    a record filed later is swept), and the lines between the dated
    note's markers in ``docs/verification.md``, which hold the mapping
    table. The markers belong to that page alone, exactly one start and
    one end in order: a marker in any other file is a finding and hides
    nothing, and a page whose markers are missing, repeated or out of
    order is a finding swept whole. The bare root and its index are not
    retired and never match; a URL segment is never in boundary form.
    """
    issues = []
    # the names stay reserved: a page or folder at the top of the mathematics
    # root taking one would turn every kept mention into a live reference
    retired_root = root / _RETIRED_ROOT
    taken = []
    for page in _RETIRED_PAGES:
        if (retired_root / f'{page}.md').is_file():
            taken.append(f'{page}.md')
    for folder in _RETIRED_FOLDERS:
        if (retired_root / folder).is_dir():
            taken.append(f'{folder}/')
    for name in taken:
        issues.append(
            f'{_RETIRED_ROOT}/{name}: reserved conventions name at the top of the'
            f' mathematics wiki (the conventions moved to {DOCS_DIR}/ on 2026-10-05)'
        )
    for path in readable_files(root):
        name = path.relative_to(root).as_posix()
        if name.startswith(_MACHINE_LOCAL_EXEMPT):
            continue
        # retained copies and the listed records keep the old paths as history
        if _RETAINED_COPY.search(name) or name in _RECORDS_KEEPING_RETIRED_PATHS:
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b'\0' in raw[:8192]:
            continue  # binary
        lines = raw.decode('utf-8', errors='replace').split('\n')
        skipped: set[int] = set()
        if name == _NOTE_PAGE:
            # the dated note's block decodes the old paths; skip it whole
            starts = [
                number
                for number, line in enumerate(lines, start=1)
                if line.strip() == _NOTE_START
            ]
            ends = [
                number
                for number, line in enumerate(lines, start=1)
                if line.strip() == _NOTE_END
            ]
            if len(starts) == 1 and len(ends) == 1 and starts[0] < ends[0]:
                skipped = set(range(starts[0], ends[0] + 1))
            else:
                issues.append(
                    f'{name}: the dated note needs exactly one start marker and one end'
                    f' marker, in order'
                )
        for number, line in enumerate(lines, start=1):
            if number in skipped:
                continue
            # a marker in any other file is a finding in its place and hides nothing
            if name != _NOTE_PAGE and line.strip() in (_NOTE_START, _NOTE_END):
                issues.append(
                    f'{name}:{number}: swap note marker outside {_NOTE_PAGE} (the markers'
                    f' belong to the dated note alone)'
                )
                continue
            for match in _RETIRED_PATTERN.finditer(line):
                token = match.group('path') or match.group('link')
                issues.append(
                    f'{name}:{number}: retired conventions path {token!r}'
                    f' (the conventions moved to {DOCS_DIR}/ on 2026-10-05)'
                )
    return issues


def _manifest_rows(
    path: pathlib.Path, declarations: set[str]
) -> tuple[dict[int, tuple[str, ...]], dict[int, tuple[str, ...]], list[str]]:
    """Read the claim rows of ``lean/Manifest.json`` under the strict shape.

    Returns a map from claim id to the axiom names in the row's
    ``compiler`` list (one record per admitted axiom and per declaration
    that uses it, with string ``axiom``, ``declaration``, and ``module``
    fields), a map from claim id to the row's ``depends`` ids (``L<n>``
    strings), and the malformed-manifest findings: a manifest without
    the ``claims`` array, a row whose ``compiler`` or ``depends`` is
    missing or of another shape, and a surfaced declaration without its
    row. A missing ``compiler`` is never read as an empty list.
    """
    # parse the JSON (the declarations reader has already vetted the object)
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except UnicodeDecodeError as e:
        return {}, {}, [f'{LEAN_MANIFEST}:1: not UTF-8 text ({e.reason})']
    except json.JSONDecodeError as e:
        return {}, {}, [f'{LEAN_MANIFEST}:1: malformed JSON ({e})']
    rows = data.get('claims')
    if not isinstance(rows, list):
        return {}, {}, [f'{LEAN_MANIFEST}:1: claims must be a list of claim rows']
    # read each row's compiler axioms and depends ids under the strict shape;
    # a malformed row is one finding, not also a missing row
    compiler = {}
    depends_by_id = {}
    rowed = set()
    issues = []
    for entry in rows:
        claim_id = entry.get('id') if isinstance(entry, dict) else None
        if not (isinstance(claim_id, str) and re.fullmatch(r'L\d+', claim_id)):
            issues.append(f'{LEAN_MANIFEST}:1: claim row without a claim id')
            continue
        rowed.add(int(claim_id[1:]))
        records = entry.get('compiler')
        if not (
            isinstance(records, list)
            and all(
                isinstance(record, dict)
                and all(isinstance(record.get(key), str) for key in _AXIOM_RECORD_KEYS)
                for record in records
            )
        ):
            issues.append(
                f'{LEAN_MANIFEST}:1: claim row {claim_id}: compiler must be a'
                f' list of axiom records'
            )
            continue
        depends = entry.get('depends')
        if not (
            isinstance(depends, list)
            and all(
                isinstance(dep, str) and re.fullmatch(r'L\d+', dep) for dep in depends
            )
        ):
            issues.append(
                f'{LEAN_MANIFEST}:1: claim row {claim_id}: depends must be a list'
                f' of claim ids'
            )
            continue
        compiler[int(claim_id[1:])] = tuple(record['axiom'] for record in records)
        depends_by_id[int(claim_id[1:])] = tuple(depends)
    # every surfaced declaration has its row
    for name in sorted(declarations):
        match = _SURFACE_PATTERN.match(name)
        if match and int(match.group(1)) not in rowed:
            issues.append(f'{LEAN_MANIFEST}:1: declaration {name!r} has no claim row')
    return compiler, depends_by_id, issues


def _manifest_declarations(path: pathlib.Path) -> set[str]:
    """Read the set of declaration names from ``lean/Manifest.json``.

    Accepts the manifest in its object form only: an object whose
    ``declarations`` array holds fully qualified declaration-name
    strings or objects carrying a ``name``.

    Raises:
        ValueError: If the JSON is malformed or not of that shape.

    """
    # parse the JSON
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except UnicodeDecodeError as e:
        raise ValueError(f'not UTF-8 text ({e.reason})') from e
    except json.JSONDecodeError as e:
        raise ValueError(f'malformed JSON ({e})') from e
    # unwrap the declarations array of the object form
    data = data.get('declarations') if isinstance(data, dict) else None
    if not isinstance(data, list):
        raise ValueError('expected a JSON object with a "declarations" array')
    # collect names from string or object entries
    result = set()
    for entry in data:
        if isinstance(entry, str):
            result.add(entry)
        elif isinstance(entry, dict) and isinstance(entry.get('name'), str):
            result.add(entry['name'])
        else:
            raise ValueError(f'unreadable declaration entry {entry!r}')
    return result


def _markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Collect current source markdown, excluding ignored scratch and runtime."""
    return [
        path
        for path in readable_files(root)
        if path.suffix == '.md'
        and not any(part.startswith('.') for part in path.relative_to(root).parts)
        and 'node_modules' not in path.relative_to(root).parts
        # a library canonical is the paper's own text, not a page
        and not is_library_canonical(root, path)
    ]


def _mask_code(text: str) -> str:
    """Blank out fenced and indented code blocks and inline code spans.

    Replaces masked characters with spaces so line and column numbers
    survive, keeping diagnostics accurate while example links inside
    code never register.
    """
    # mask code blocks line-by-line
    lines = text.split('\n')
    fence = None
    indented = False
    listed = False
    blank = True
    for index, line in enumerate(lines):
        match = _FENCE_PATTERN.match(line)
        # inside a fenced block, a closing fence of the same character, at
        # least as long and alone on its line, ends the block, and the line
        # after it may open an indented one as a line after a blank may
        if fence is not None:
            if (
                match
                and match.group(1)[0] == fence[0]
                and len(match.group(1)) >= len(fence)
                and not line[match.end() :].strip()
            ):
                fence = None
                blank = True
            lines[index] = ' ' * len(line)
            continue
        # a blank line closes no block and lets an indented one open
        if not line.strip():
            blank = True
            continue
        # an opening fence starts a block; its info string is blanked too
        if match:
            fence = match.group(1)
            indented = False
            lines[index] = ' ' * len(line)
            continue
        # an indented code block opens on a line indented four columns or more
        # (a tab counts as four) after a blank line, unless a list item is open
        # above it, whose continuation indents as far; a line indented less
        # closes the block and re-reads the list context
        expanded = line.expandtabs(4)
        if len(expanded) - len(expanded.lstrip(' ')) < 4:
            indented = False
            listed = bool(_LIST_ITEM_PATTERN.match(expanded))
        elif blank and not listed:
            indented = True
        blank = False
        if indented:
            lines[index] = ' ' * len(line)
            continue
        # mask inline code spans on content lines
        lines[index] = re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), line)
    # return the masked text
    return '\n'.join(lines)


def _leaves_root(root: pathlib.Path, base: pathlib.Path, target: str) -> bool:
    """Return whether ``target``, read from ``base`` inside ``root``, climbs above it.

    The climb is walked step by step rather than judged by where it ends, so a
    target that leaves the repository and comes back in through the checkout's
    own folder name still leaves it.
    """
    # walk the target's steps from the base's depth below the root
    depth = len(base.relative_to(root).parts)
    for part in pathlib.PurePosixPath(target).parts:
        if part == '..':
            depth -= 1
            if depth < 0:
                return True
        else:
            depth += 1
    return False
