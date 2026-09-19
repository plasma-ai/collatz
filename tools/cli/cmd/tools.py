"""Implements `collatz` commands."""

from __future__ import annotations

import pathlib
from typing import Optional

import typer

import tools
import tools.core.display_extinction
import tools.core.gate
import tools.core.hooks
import tools.core.ledger
import tools.core.reflint
import tools.core.screen
from tools.constants import LEDGER_FILE, MATH_DIR, STANDING_FILE

from ..utils import command

__all__ = [
    'version',
    'ledger',
    'reflint',
    'display_gate',
    'gate',
    'screen',
    'install_hooks',
]


def version(app: typer.Typer) -> typer.Typer:
    """Register the ``--version`` flag on the root callback."""

    def _version_callback(value: bool) -> None:
        """Print the running ``tools`` package's version and exit."""
        if value:
            typer.echo(tools.__version__)
            raise typer.Exit()

    # version flag
    version_help = 'Show the version and exit.'
    version = typer.Option(
        None,
        '--version',
        callback=_version_callback,
        is_eager=True,
        help=version_help,
    )

    @app.callback()
    def _main(version: Optional[bool] = version) -> None:
        """Command-line interface for the Collatz corpus."""

    return app


def ledger(app: typer.Typer) -> typer.Typer:
    """Register the ``ledger`` command."""
    # math root option
    path_help = 'Corpus root holding theory/ claims (default: collatz/ under the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # check flag
    check_help = 'Report staleness without writing (exit 1 when either view is stale).'
    check = typer.Option(False, '--check', help=check_help)

    @command(app, 'ledger')
    def _ledger(
        path: Optional[str] = path,
        check: bool = check,
    ) -> None:
        """Regenerate the claim ledger and standing view from claim frontmatter.

        Scans the corpus's theory/ tree for claim folders once and
        rewrites both generated views -- `lemmas.md` (one row per claim
        with the exact statement) and `standing.md` (the compact
        standing table) -- preserving each existing file's frontmatter
        and naming each view written. An empty corpus yields valid
        empty views. Malformed claim frontmatter, a claim-shaped folder
        outside a legal claim home, or one without an `_index.md` fails
        the run, naming every offending folder. With --check, reports
        each stale view without writing; scripts should branch on the
        exit code (0 current, 1 stale).
        """
        # resolve the math root
        root = _resolve_math_root(path)
        # check mode: report staleness without writing
        if check:
            stale = tools.core.ledger.stale_views(root)
            if stale:
                for name in stale:
                    typer.echo(f'{name} is stale (run `collatz ledger` to apply).')
                raise SystemExit(1)
            typer.echo(f'{LEDGER_FILE} and {STANDING_FILE} are up to date.')
            return
        # regenerate the views, naming each one rewritten
        written = tools.core.ledger.write_views(root)
        for name in written:
            typer.echo(f'Wrote {name}.')
        if not written:
            typer.echo(f'{LEDGER_FILE} and {STANDING_FILE} are up to date.')

    return app


def reflint(app: typer.Typer) -> typer.Typer:
    """Register the ``reflint`` command."""
    # repository root option
    path_help = 'Repository root to lint (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)

    @command(app, 'reflint')
    def _reflint(
        path: Optional[str] = path,
    ) -> None:
        """Lint every reference surface of the repository.

        Checks six surfaces: relative markdown path references resolve
        (including plain cross-root links); wikilinks under the wiki
        roots resolve to a page or asset; generated files regenerate
        to an empty diff (the ledger scan's claim-frontmatter findings
        surface here); every `depends_on` id names an existing claim;
        the claim surface and the Lean manifest name each other
        exactly and agree on the compiler assumption (skipped with a
        note while lean/ is absent); and every tracked or non-ignored
        untracked text file is free of machine-local references (home
        paths, the private temp root, paths into another checkout's
        `.fractal/` or `.worktrees/` tree; those two trees are
        themselves exempt and noted). Scripts should branch on the
        exit code rather than parse the findings (0 clean, 1 findings).
        """
        # resolve the repository root
        if path:
            root = pathlib.Path(path).expanduser().resolve()
        else:
            root = pathlib.Path.cwd()
        if not root.is_dir():
            raise NotADirectoryError(f'No repository at: {root}')
        # lint the reference surfaces
        report = tools.core.reflint.lint_references(root)
        # disclose advisory notes on stderr
        for note in report.notes:
            typer.echo(note, err=True)
        # report findings and gate the exit code
        if not report.clean:
            for issue in report.issues:
                typer.echo(issue)
            raise SystemExit(1)
        typer.echo('No reference issues found.')

    return app


def display_gate(app: typer.Typer) -> typer.Typer:
    """Register the ``display-gate`` command."""
    # repository root option
    path_help = 'Repository root to audit (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)

    @command(app, 'display-gate')
    def _display_gate(
        path: Optional[str] = path,
    ) -> None:
        """Gate rational and registered irrational decimal displays.

        Recursively scans every `.md` and `.py` file under `collatz/`,
        reports each parsed rational display with its original source
        line and exact direction, and verifies the registered repaired
        and irrational sites. Exit 0 means the rational checks pass and
        the registered sites remain present; exponent expressions and
        unregistered irrational displays are outside this coverage.
        """
        # resolve the repository root
        if path:
            root = pathlib.Path(path).expanduser().resolve()
        else:
            root = pathlib.Path.cwd()
        # run the complete audit; issues go to stdout, notes to stderr —
        # the one stream convention every collatz command shares
        report = tools.core.display_extinction.audit_display_extinction(root)
        for hit in report.hits:
            typer.echo(
                f'{hit.direction:10s} {hit.path}:{hit.line}  '
                f'`{hit.display}`  exact={hit.exact}',
                err=hit.offending is False,
            )
        for issue in report.issues:
            suffix = f'  `{issue.display}`' if issue.display else ''
            typer.echo(f'{issue.path}:{issue.line}: {issue.message}{suffix}')
        typer.echo(
            f'files swept: {report.files_swept}; '
            f'displays parsed: {len(report.hits)}; '
            f'offending: {len(report.offending)}; '
            f'other issues: {len(report.issues)}',
            err=True,
        )
        if not report.clean:
            raise SystemExit(1)
        typer.echo('Display extinction passed.')

    return app


def gate(app: typer.Typer) -> typer.Typer:
    """Register the ``gate`` command."""
    # repository root option
    path_help = 'Repository root to gate (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # lean flag
    lean_help = (
        'Run the heavy Lean legs (build + audit + self-test stamp) and refresh their'
        ' validated-tree receipt (mutex with --lean-if-changed).'
    )
    lean = typer.Option(False, '--lean', help=lean_help)
    # lean-if-changed flag
    lean_if_changed_help = (
        'Run the Lean legs only when the prospective lean/ tree differs from the'
        ' validated-tree receipt lean/.lake/validated.json (mutex with --lean).'
    )
    lean_if_changed = typer.Option(
        False, '--lean-if-changed', help=lean_if_changed_help
    )
    # pre-commit flag
    precommit_help = 'Run the pre-commit leg (on by default).'
    precommit = typer.Option(True, '--precommit/--no-precommit', help=precommit_help)
    # strict flag
    strict_help = (
        'Fail a leg whose required tool (wiki, pre-commit) is unavailable'
        ' instead of skipping it.'
    )
    strict = typer.Option(False, '--strict', help=strict_help)

    @command(app, 'gate')
    def _gate(
        path: Optional[str] = path,
        lean: bool = lean,
        lean_if_changed: bool = lean_if_changed,
        precommit: bool = precommit,
        strict: bool = strict,
    ) -> None:
        """Run the whole convention-6 gate battery as one command.

        Runs every binding pre-commit gate with a per-leg summary and
        one exit code: generated-view freshness, `wiki update`/`wiki
        lint` per wiki root, the reference linter, the display gate,
        the tools test suite, and pre-commit. The Lean legs are opt-in:
        --lean always runs them and refreshes the validated-tree
        receipt (lean/.lake/validated.json); --lean-if-changed skips
        them while the receipt names the prospective lean/ tree and
        runs them otherwise; without either they report SKIPPED -- a
        skipped leg is visible, never silently certified. A cold
        lean/.lake cache or a missing lake fails a requested Lean leg
        instead of building from scratch or skipping. With --strict, a
        leg whose required tool (wiki, pre-commit) is unavailable fails
        instead of skipping.
        """
        # validate arguments
        if lean and lean_if_changed:
            raise typer.BadParameter(
                '--lean and --lean-if-changed are mutually exclusive.'
            )
        # resolve the repository root
        if path:
            root = pathlib.Path(path).expanduser().resolve()
        else:
            root = pathlib.Path.cwd()
        if not root.is_dir():
            raise NotADirectoryError(f'No repository at: {root}')
        # run the battery and print the per-leg summary
        legs = tools.core.gate.run_gate(
            root,
            lean=lean,
            lean_if_changed=lean_if_changed,
            precommit=precommit,
            strict=strict,
        )
        failed = [leg for leg in legs if leg.failed]
        for leg in legs:
            detail = f'  {leg.detail}' if leg.detail else ''
            typer.echo(f'[{leg.state}] {leg.name}{detail}', err=not leg.failed)
        typer.echo(
            f'gate: {len(legs)} leg(s), {len(failed)} failed',
            err=not failed,
        )
        if failed:
            raise SystemExit(1)
        typer.echo('Gate battery passed.')

    return app


def screen(app: typer.Typer) -> typer.Typer:
    """Register the ``screen`` command."""
    # options mirror the integration gate's contract
    path_help = 'Repository root holding the branches (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    owner_help = "The candidate's owner (custody exemption is by this name)."
    owner = typer.Option(..., '--owner', help=owner_help)
    docket_help = 'Comma-separated owned path prefixes.'
    docket = typer.Option(..., '--docket', help=docket_help)
    target_help = 'Target ref the candidate would merge into.'
    target = typer.Option(..., '--target', help=target_help)
    candidate_help = 'Candidate ref to screen.'
    candidate = typer.Option(..., '--candidate', help=candidate_help)
    id_block_help = 'lo:hi allocated claim ids (required for fresh mints).'
    id_block = typer.Option(None, '--id-block', help=id_block_help)
    custody_help = 'prefix=custodian (repeatable).'
    custody = typer.Option([], '--custody', help=custody_help)
    exclude_prefix_help = (
        'Directory prefix to exclude from the screened delta (repeatable; '
        'none by default). The caller must remove these records before merging.'
    )
    exclude_prefix = typer.Option([], '--exclude-prefix', help=exclude_prefix_help)
    anchor_help = (
        'Reference revision recorded in output; does not select the checked trees.'
    )
    anchor = typer.Option('HEAD', '--anchor', help=anchor_help)
    admit_help = 'CHECK:path finding to waive (repeatable; each needs a --warrant).'
    admit = typer.Option([], '--admit', help=admit_help)
    warrant_help = 'Warrant text for the matching --admit, in order.'
    warrant = typer.Option([], '--warrant', help=warrant_help)

    @command(app, 'screen')
    def _screen(
        path: Optional[str] = path,
        owner: str = owner,
        docket: str = docket,
        target: str = target,
        candidate: str = candidate,
        id_block: Optional[str] = id_block,
        custody: list[str] = custody,
        exclude_prefix: list[str] = exclude_prefix,
        anchor: str = anchor,
        admit: list[str] = admit,
        warrant: list[str] = warrant,
    ) -> None:
        """Screen a candidate branch before it merges.

        The integration gate's runnable carrier
        (wiki/integration_gate.md): resolves the hashes, rehearses the
        merge in a scratch worktree, prints one verdict line per check
        and a final verdict. Exit 0 iff no BLOCK and the baseline
        holds; FLAGs report for a reader's ruling and never block by
        themselves. A recorded waiver (`--admit CHECK:path` with its
        `--warrant '<text>'`) prints a WAIVED verdict line so the
        output is the complete decision record.
        """
        # validate arguments
        try:
            tools.core.screen._id_bounds(id_block)
        except ValueError as e:
            raise typer.BadParameter(str(e)) from None
        if any(not prefix.strip() for prefix in docket.split(',')):
            raise typer.BadParameter(
                '--docket must contain nonempty comma-separated path prefixes.'
            )
        for entry in custody:
            prefix, _, custodian = entry.partition('=')
            if entry.count('=') != 1 or not prefix.strip() or not custodian.strip():
                raise typer.BadParameter(
                    'Each --custody must be prefix=custodian with nonempty components.'
                )
        # pair the recorded waivers
        if len(admit) != len(warrant):
            raise typer.BadParameter(
                'Each --admit requires exactly one --warrant, in order.'
            )
        admissions = []
        for entry, text in zip(admit, warrant):
            check, _, admitted = entry.partition(':')
            if check not in tools.core.screen._WAIVABLE or not admitted.strip():
                raise typer.BadParameter(
                    '--admit must be CHECK:path with a nonempty path and'
                    f' CHECK one of {", ".join(tools.core.screen._WAIVABLE)}.'
                )
            if not text.strip():
                raise typer.BadParameter('Each --warrant must contain nonblank text.')
            admissions.append(
                tools.core.screen.Admission(check=check, path=admitted, warrant=text)
            )
        # resolve the repository root
        if path:
            root = pathlib.Path(path).expanduser().resolve()
        else:
            root = pathlib.Path.cwd()
        if not root.is_dir():
            raise NotADirectoryError(f'No repository at: {root}')
        # run the screen and print its record
        result = tools.core.screen.run_screen(
            root,
            owner=owner,
            docket=docket,
            target=target,
            candidate=candidate,
            id_block=id_block,
            custody=tuple(custody),
            anchor=anchor,
            admissions=tuple(admissions),
            exclude_prefix=tuple(exclude_prefix),
        )
        for line in result.lines:
            typer.echo(line)
        raise SystemExit(result.exit_code)

    return app


def install_hooks(app: typer.Typer) -> typer.Typer:
    """Register the ``install-hooks`` command."""
    # repository root option
    path_help = 'Repository root to install into (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)

    @command(app, 'install-hooks')
    def _install_hooks(
        path: Optional[str] = path,
    ) -> None:
        """Install the repo-local git hooks (the pre-push backstop).

        Writes `.git/hooks/pre-push` to reject pushed tips containing
        runtime records: `.worktrees/`, `tmp/`, and `collatz/tmp/`
        whole, and under `.fractal/` the names Fractal's exclude
        template hides plus every estate path outside its commit
        pipeline's record allowlist, so tracked node seeds publish
        while runtime state cannot. Clean contribution branches may
        be pushed. The guard checks each tip's tree, not its history.
        The hook then hands the pushed refs to `git lfs pre-push`,
        which uploads the objects behind the PDF pointers, and fails
        the push with exit 2 when git-lfs is not installed.
        In a linked worktree the hook lands in the
        clone's shared common git directory, guarding every checkout;
        the path printed is the hook's resolved location.
        Re-running is idempotent: the installer overwrites only its
        own hook, replaces Git LFS's own pre-push hook (written by
        `git lfs install` and by a clone made with the LFS filters
        set) because this hook performs that upload itself, and
        refuses to clobber any other pre-push hook. Run it after
        `git lfs install`.
        """
        # resolve the repository root
        if path:
            root = pathlib.Path(path).expanduser().resolve()
        else:
            root = pathlib.Path.cwd()
        if not root.is_dir():
            raise NotADirectoryError(f'No repository at: {root}')
        # install the pre-push backstop, naming the hook where it landed
        hook, changed = tools.core.hooks.install_pre_push(root)
        if changed:
            typer.echo(f'Wrote {hook}.')
        else:
            typer.echo(f'{hook} is up to date.')

    return app


# ------ helper functions


def _resolve_math_root(path: Optional[str]) -> pathlib.Path:
    """Resolve the math root from ``--path`` or the cwd default.

    An explicit ``path`` must name an existing directory; the default
    is ``collatz/`` under the current working directory.

    Raises:
        NotADirectoryError: If the resolved root does not exist.

    """
    # resolve an explicit path as given
    if path:
        result = pathlib.Path(path).expanduser().resolve()
    else:
        result = pathlib.Path.cwd() / MATH_DIR
    # validate the boundary
    if not result.is_dir():
        raise NotADirectoryError(f'No math root at: {result}')
    # return the resolved root
    return result
