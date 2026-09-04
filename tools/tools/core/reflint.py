"""Implements the repository reference linter.

Six surfaces are checked across the repository: every relative path
reference in markdown resolves on disk (including the plain relative
links that cross the ``math/`` and ``wiki/`` roots), every wikilink
under the three wiki roots resolves to a page or asset, generated files
regenerate to an empty diff, the approach-ladder entries under
``math/`` obey the door law (per-rung status vocabulary, one slug per
ladder, no nested ladders under lead or route entries), -- when
``lean/`` exists -- the claim surface and ``lean/Manifest.json`` join
coherently: tier-2 claims name manifest declarations, manifest
claim-surface declarations belong to pinned claims whose status matches
what was declared, and every kernel dependency the manifest records for
a claim is disclosed in that claim's ``depends_on`` frontmatter, and
every tracked text file is free of machine-local references (absolute
home paths, the private temp root, cross-world node estate paths) —
the convention-8 sweep, unmasked and repository-wide.
Findings are ``path:line: message`` diagnostics; advisory notes (a
skipped manifest check while ``lean/`` is absent, a proof landed ahead
of its wiki promotion) travel separately.
"""

from __future__ import annotations

import dataclasses
import json
import os
import pathlib
import re
from typing import Optional

from wiki.core import format

import tools.core.ledger
from tools.constants import (
    CLAIM_INDEX,
    LADDER_DIRS,
    LADDER_STATUSES,
    LEAN_MANIFEST,
    LEDGER_FILE,
    MATH_DIR,
)
from tools.typing import PathLike

__all__ = [
    'LintReport',
    'lint_references',
]

#: directories never descended into during the markdown walk
_SKIP_DIRS = ('node_modules',)

#: wiki root directories scanned for wikilinks, at the repository root
_WIKI_ROOTS = (MATH_DIR, 'wiki', 'helm')

#: inline markdown link (or image), capturing the target
_LINK_PATTERN = re.compile(r'!?\[[^\]]*\]\(([^()\s]+)(?:\s+"[^"]*")?\)')

#: wikilink (plain or labeled), capturing the target
_WIKILINK_PATTERN = re.compile(r'\[\[([^\]]+)\]\]')

#: URL schemes that mark a link as external
_SCHEME_PATTERN = re.compile(r'^[a-z][a-z0-9+.-]*:')

#: claim-surface Lean declaration (``Collatz.L<id>.<leaf>``)
_SURFACE_PATTERN = re.compile(r'^Collatz\.L(\d+)\.(statement|claim|refutation)$')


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

    Walks all tracked-tree markdown for relative path references that
    fail to resolve, resolves every wikilink under the wiki roots,
    regenerates the ledger against ``math/`` to verify an empty diff,
    checks the approach-ladder entries under ``math/`` against the
    door law, and cross-checks the claim surface against
    ``lean/Manifest.json`` in both directions -- skipping that check
    with a note while ``lean/`` is absent.
    """
    # normalize the root
    root = pathlib.Path(root).expanduser().resolve()
    # sweep the five reference surfaces
    issues = []
    notes = []
    issues.extend(_lint_markdown_links(root))
    issues.extend(_lint_wikilinks(root))
    issues.extend(_lint_generated(root))
    issues.extend(_lint_ladder(root))
    issues.extend(_lint_depends_on(root))
    manifest_issues, manifest_notes = _lint_lean_manifest(root)
    issues.extend(manifest_issues)
    notes.extend(manifest_notes)
    machine_issues, machine_notes = _lint_machine_local(root)
    issues.extend(machine_issues)
    notes.extend(machine_notes)
    # return the assembled report
    return LintReport(issues=tuple(issues), notes=tuple(notes))


# ------ helper functions


def _lint_markdown_links(root: pathlib.Path) -> list[str]:
    """Check that every relative markdown path reference resolves on disk.

    External schemes, pure anchors, and wikilinks are out of scope
    (wikilinks resolve within one wiki root and are the wikilink
    sweep's surface); fenced code blocks and inline code spans are masked so
    example links never count. Absolute-path targets are findings --
    intra-repo references must survive clones and worktrees.
    """
    # walk every markdown file outside skipped subtrees
    issues = []
    for path in _markdown_files(root):
        relative = path.relative_to(root).as_posix()
        text = path.read_text(encoding='utf-8')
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
                # resolve the target against the referencing file
                anchor = target.split('#', 1)[0]
                resolved = (path.parent / anchor).resolve()
                if not resolved.exists():
                    issues.append(f'{relative}:{number}: broken reference {target!r}')
    # return the findings
    return issues


def _lint_wikilinks(root: pathlib.Path) -> list[str]:
    """Check that every wikilink under the wiki roots resolves on disk.

    ``wiki lint`` is blind to directory-form links that do not arrive,
    so every ``[[target]]`` under the wiki roots is resolved here:
    root-relative first, then relative to the referencing page. Page
    links carry no extension and resolve as ``<target>.md``; asset
    links (evidence scripts, PDFs) carry theirs and resolve as-is.
    Fenced code blocks and inline code spans are masked so example
    links never count, and placeholder targets (carrying ``…`` or
    ``<``) are doc examples -- skipped, never gated.
    """
    # walk every markdown file under the wiki roots present
    issues = []
    for wiki_root in (root / name for name in _WIKI_ROOTS):
        if not wiki_root.is_dir():
            continue
        for path in sorted(wiki_root.rglob('*.md')):
            relative = path.relative_to(root).as_posix()
            # scan the masked page whole -- labels wrap across lines
            masked = _mask_code(path.read_text(encoding='utf-8'))
            for match in _WIKILINK_PATTERN.finditer(masked):
                number = masked.count('\n', 0, match.start()) + 1
                # table cells escape the label pipe as \| -- split on
                # both forms and drop the escape's backslash
                target = match.group(1).split('|')[0].split('#')[0]
                target = target.rstrip('\\').strip()
                # skip empty targets and placeholder doc examples
                if not target or '…' in target or '<' in target:
                    continue
                # extensionless targets are pages and resolve as
                # <target>.md; targets with one resolve as-is; an
                # extensionless target naming a real artifact file
                # (e.g. SHA256SUMS) resolves literally -- the wiki
                # generator itself emits such link rows
                name = target if pathlib.Path(target).suffix else f'{target}.md'
                if (wiki_root / name).is_file() or (wiki_root / target).is_file():
                    continue
                if (path.parent / name).is_file() or (path.parent / target).is_file():
                    continue
                issues.append(f'{relative}:{number}: dangling wikilink {target!r}')
    # return the findings
    return issues


def _lint_generated(root: pathlib.Path) -> list[str]:
    """Check that generated files regenerate to an empty diff.

    The one generated view is the claim ledger: when a ``math/`` tree
    exists, its ``lemmas.md`` must exist and match regeneration
    byte-for-byte; claim-frontmatter problems surface here as
    per-file findings.
    """
    # a repository without a math tree has no generated views
    math_root = root / MATH_DIR
    if not math_root.is_dir():
        return []
    # regenerate the ledger, converting scan failures to findings
    ledger = math_root / LEDGER_FILE
    where = f'{MATH_DIR}/{LEDGER_FILE}'
    try:
        content = tools.core.ledger.generate_ledger(math_root)
    except ValueError as e:
        return [f'{MATH_DIR}/{line}' for line in f'{e}'.split('\n')]
    # require the on-disk ledger to match byte-for-byte
    if not ledger.is_file():
        return [f'{where}:1: missing generated ledger (run `tools ledger`)']
    if ledger.read_text(encoding='utf-8') != content:
        return [f'{where}:1: stale generated ledger (run `tools ledger`)']
    return []


def _lint_ladder(root: pathlib.Path) -> list[str]:
    """Check the approach-ladder entries under ``math/`` against the door law.

    Every entry directory under a ``leads/``, ``routes/``, or
    ``doors/`` folder carries ``status:`` in its ``_index.md``
    frontmatter, drawn from the rung's exact vocabulary (leads and
    routes: open | dead; doors: open | walled | dormant); one slug
    never sits on two rungs of the same ladder; and lead and route
    entries never carry nested ``leads/`` or ``routes/`` of their own
    (a door, sharing the claim shape, may). The rung folders' own
    tool-owned ``_index.md`` cards are exempt, and ``evidence/`` and
    ``library/`` subtrees are never descended into.
    """
    # a repository without a math tree has no ladder to lint
    math_root = root / MATH_DIR
    if not math_root.is_dir():
        return []
    # walk the tree for rung folders, pruning non-ladder subtrees
    issues = []
    rungs: dict[tuple[str, str], str] = {}
    for dirpath, dirnames, _ in os.walk(math_root):
        dirnames[:] = sorted(
            name
            for name in dirnames
            if not name.startswith('.') and name not in ('evidence', 'library')
        )
        folder = pathlib.Path(dirpath)
        rung = folder.name
        if rung not in LADDER_DIRS:
            continue
        relative = folder.relative_to(root).as_posix()
        # a leads/ or routes/ folder nested inside a lead or route entry
        if rung != 'doors':
            enclosing = next(
                (
                    part
                    for part in reversed(relative.split('/')[:-1])
                    if part in LADDER_DIRS
                ),
                None,
            )
            if enclosing is not None and enclosing != 'doors':
                issues.append(
                    f'{relative}: nested {rung}/ inside a {enclosing} entry'
                    f' (lead and route entries never carry their own ladders)'
                )
        # check each entry's status against the rung's vocabulary
        home = relative.rsplit('/', 1)[0]
        options = ' | '.join(LADDER_STATUSES[rung])
        for slug in dirnames:
            where = f'{relative}/{slug}/{CLAIM_INDEX}'
            status = _entry_status(folder / slug / CLAIM_INDEX)
            if status is None:
                issues.append(f'{where}:1: missing status (expected {options})')
            elif status not in LADDER_STATUSES[rung]:
                issues.append(
                    f'{where}:1: invalid status {status!r} (expected {options})'
                )
            # one slug never sits on two rungs of the same ladder
            first = rungs.setdefault((home, slug), rung)
            if first != rung:
                issues.append(
                    f'{where}:1: duplicate ladder slug {slug!r}'
                    f' (also under {home}/{first}/)'
                )
    # return the findings
    return issues


def _entry_status(index: pathlib.Path) -> Optional[str]:
    """Read one ladder entry's ``status:`` frontmatter value.

    A missing index, missing frontmatter, or missing key all read as
    ``None`` -- the caller flags each as one missing-status finding.
    """
    # an entry without its index has no status at all
    if not index.is_file():
        return None
    # read the status key from the frontmatter block
    frontmatter, _ = format.extract_frontmatter(
        index.read_text(encoding='utf-8').split('\n')
    )
    if not frontmatter:
        return None
    return format.read_frontmatter_field(frontmatter, 'status')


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
    proof actually rides on. While ``lean/`` is absent the check is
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
    # read the declared names
    try:
        declarations = _manifest_declarations(manifest_path)
    except ValueError as e:
        return [f'{LEAN_MANIFEST}:1: {e}'], []
    # scan the claims (scan failures already surface via the ledger check)
    math_root = root / MATH_DIR
    try:
        claims = tools.core.ledger.scan_claims(math_root)
    except (ValueError, FileNotFoundError):
        return [], []
    # forward: every tier-2 claim's declaration appears in the manifest
    issues = []
    notes = []
    by_id = {claim.id: claim for claim in claims}
    for claim in claims:
        if claim.tier == 2 and claim.lean not in declarations:
            issues.append(
                f'{MATH_DIR}/{claim.path}/{CLAIM_INDEX}:1: lean declaration'
                f' {claim.lean!r} not in {LEAN_MANIFEST}'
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
                f' of the claim\'s own declarations in {LEAN_MANIFEST}'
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
                f'{LEAN_MANIFEST}:1: L{claim_id} declares both claim and'
                f' refutation'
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
                f'{where}: status proved but no claim declaration in'
                f' {LEAN_MANIFEST}'
            )
        if 'claim' in leaves and claim.status == 'open':
            notes.append(
                f'{MATH_DIR}/{claim.path}: proven in Lean while status is'
                f' open (wiki promotion pending)'
            )
    # kernel dependency disclosure: every manifest depends id is on the page
    for claim_id, depends in sorted(_manifest_depends(manifest_path).items()):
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


#: convention-8 patterns: machine-local homes and cross-world node paths.
#: Each source is written so it never matches its own text (bracketed
#: slashes), keeping this module clean under its own sweep.
_MACHINE_LOCAL_PATTERNS = (
    ('machine-local home path', re.compile(r'[/]Users[/]')),
    ('machine-local home path', re.compile(r'[/]home[/][a-z]')),
    ('machine-local temp path', re.compile(r'[/]private[/]tmp')),
    (
        'cross-world node path',
        re.compile(r'\.fractal[/][A-Za-z0-9_-]+\.[A-Za-z0-9_.-]*'),
    ),
    ('cross-world worktree path', re.compile(r'\.worktrees[/]')),
)

#: tracked path prefixes exempt from the convention-8 sweep: the node
#: estates themselves (other worlds by definition, pending disposal)
# (prefixes assembled so this module never matches its own sweep)
_MACHINE_LOCAL_EXEMPT = ('.fractal' + '/', '.worktrees' + '/')

#: tracked paths exempt from the convention-8 sweep: the package skills the
#: node templates mirror byte-for-byte from the fractal seed (fractal's text,
#: not this repository's -- a template's skills/ deploys wholesale)
_MACHINE_LOCAL_EXEMPT_RE = re.compile(
    r'^nodes/[^/]+/skills/(fractal|memory|radio|wiki)/'
)


def _lint_machine_local(root: pathlib.Path) -> tuple[list[str], list[str]]:
    """Sweep every tracked text file for machine-local references.

    Convention 8: committed content never references other worlds — no
    absolute home paths, no private temp root, no cross-world node
    estate paths. The sweep is unmasked (code spans and fences count:
    driver source and run recipes leaked exactly there) and covers ALL
    tracked text files, read from ``git ls-files``; binary files are
    sniffed and skipped. Outside a git checkout the sweep is skipped
    with a note — untracked scratch must never red the gate.
    """
    import subprocess

    listing = subprocess.run(
        ['git', 'ls-files', '-z'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if listing.returncode != 0:
        return [], ['not a git checkout; machine-local sweep skipped']
    issues = []
    notes = []
    for name in sorted(filter(None, listing.stdout.split('\0'))):
        if name.startswith(_MACHINE_LOCAL_EXEMPT):
            continue
        if _MACHINE_LOCAL_EXEMPT_RE.match(name):
            continue
        path = root / name
        if not path.is_file():
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b'\0' in raw[:8192]:
            continue  # binary
        text = raw.decode('utf-8', errors='replace')
        for number, line in enumerate(text.split('\n'), start=1):
            for label, pattern in _MACHINE_LOCAL_PATTERNS:
                match = pattern.search(line)
                if match:
                    issues.append(
                        f'{name}:{number}: {label} {match.group(0)!r}'
                    )
                    break
    notes.append(
        'machine-local sweep exempts the node estate trees'
        ' (other worlds by definition, pending disposal)'
        ' and the package-skill mirrors under nodes/'
    )
    return issues, notes


def _manifest_declarations(path: pathlib.Path) -> set[str]:
    """Read the set of declaration names from ``lean/Manifest.json``.

    Accepts the manifest as either a JSON array of fully qualified
    declaration-name strings or an object whose ``declarations`` array
    holds strings or objects carrying a ``name``.

    Raises:
        ValueError: If the JSON is malformed or matches neither shape.

    """
    # parse the JSON
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        raise ValueError(f'malformed JSON ({e})') from e
    # unwrap the declarations array
    if isinstance(data, dict):
        data = data.get('declarations')
    if not isinstance(data, list):
        raise ValueError(
            'expected a JSON array of declaration names or an object'
            ' with a "declarations" array'
        )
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


def _manifest_depends(path: pathlib.Path) -> dict[int, tuple[str, ...]]:
    """Read per-claim kernel dependencies from ``lean/Manifest.json``.

    Returns a map from claim id to the row's ``depends`` ids (``L<n>``
    strings). Manifests without per-claim rows (the plain declaration
    array) or without ``depends`` fields read as empty -- the caller
    checks only what the manifest records.
    """
    # parse the JSON (the declarations reader has already vetted it)
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        return {}
    # collect each claim row's depends ids
    result = {}
    for entry in data.get('claims') or []:
        if not isinstance(entry, dict):
            continue
        claim_id = entry.get('id')
        depends = entry.get('depends')
        if not (isinstance(claim_id, str) and re.fullmatch(r'L\d+', claim_id)):
            continue
        if isinstance(depends, list) and all(
            isinstance(dep, str) for dep in depends
        ):
            result[int(claim_id[1:])] = tuple(depends)
    return result


def _markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Collect the repository's markdown files, skipping non-tree subtrees.

    Dot directories (``.git``, ``.fractal``, ``.worktrees``, ``.wiki``)
    and the directories in ``_SKIP_DIRS`` are pruned.
    """
    # walk the tree, pruning skipped directories
    result = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            name
            for name in dirnames
            if not name.startswith('.') and name not in _SKIP_DIRS
        )
        for filename in sorted(filenames):
            if filename.endswith('.md'):
                result.append(pathlib.Path(dirpath) / filename)
    # return the collected files
    return result


def _mask_code(text: str) -> str:
    """Blank out fenced code blocks and inline code spans.

    Replaces masked characters with spaces so line and column numbers
    survive, keeping diagnostics accurate while example links inside
    code never register.
    """
    # mask fenced blocks line-by-line
    lines = text.split('\n')
    masked = []
    fence = None
    for line in lines:
        stripped = line.lstrip()
        if fence is None and stripped.startswith(('```', '~~~')):
            fence = stripped[:3]
            masked.append(' ' * len(line))
            continue
        if fence is not None:
            if stripped.startswith(fence):
                fence = None
            masked.append(' ' * len(line))
            continue
        # mask inline code spans on content lines
        masked.append(re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), line))
    # return the masked text
    return '\n'.join(masked)
