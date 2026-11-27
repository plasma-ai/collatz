"""Implements ``collatz`` commands."""

from __future__ import annotations

import pathlib
import shlex
from typing import Optional

import typer

import tools
import tools.core.audits
import tools.core.display_extinction
import tools.core.evidence
import tools.core.gate
import tools.core.hooks
import tools.core.ledger
import tools.core.problem_claims
import tools.core.reflint
import tools.core.screen
from tools.constants import LEDGER_FILE, MATH_DIR, STANDING_FILE

from ..utils import command, resolve_root

__all__ = [
    'version',
    'ledger',
    'reflint',
    'display_gate',
    'gate',
    'evidence',
    'lead_audit',
    'license_audit',
    'problem_claims',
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
        """Shared tools for the Collatz corpus."""

    return app


def ledger(app: typer.Typer) -> typer.Typer:
    """Register the ``ledger`` command."""
    # repository root option
    path_help = 'Repository root (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # check flag
    check_help = (
        'Report staleness without writing (exit 1 when either view is stale or a'
        ' claim has a finding).'
    )
    check = typer.Option(False, '--check', help=check_help)

    @command(app, 'ledger')
    def _ledger(
        path: Optional[str] = path,
        check: bool = check,
    ) -> None:
        """Regenerate the claim ledger and standing view from claim metadata.

        Scans the corpus's theory/ tree for claim folders once and
        rewrites both generated views -- `lemmas.md` (one row per claim
        with the exact statement) and `standing.md` (the compact
        standing table) -- preserving each existing file's frontmatter
        and naming each view written. An empty corpus yields valid
        empty views. Malformed claim frontmatter, a claim-shaped folder
        outside a legal claim home, or one without an `_index.md` fails
        the run, naming every offending folder. With --check, reports
        each stale view without writing, and each such claim problem as a
        finding; scripts should branch on the exit code (0 current, 1
        stale views or claim findings, 2 a command or usage error).
        """
        # resolve the repository root
        root = resolve_root(path)
        # check mode: report staleness and claim findings without writing
        if check:
            try:
                stale = tools.core.ledger.stale_views(root / MATH_DIR)
            except ValueError as e:
                for line in f'{e}'.split('\n'):
                    typer.echo(f'{MATH_DIR}/{line}')
                raise SystemExit(1) from None
            if stale:
                for name in stale:
                    typer.echo(f'{name} is stale (run `collatz ledger` to apply).')
                raise SystemExit(1)
            typer.echo(f'{LEDGER_FILE} and {STANDING_FILE} are up to date.')
            return
        # regenerate the views, naming each one rewritten
        written = tools.core.ledger.write_views(root / MATH_DIR)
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

        Checks seven surfaces: relative markdown path references resolve
        (including plain cross-root links); generated files regenerate
        to an empty diff (the ledger scan's claim-frontmatter findings
        surface here); every `depends_on` id names an existing claim;
        every tier or status a research page writes beside a cited claim
        id is the ledger's, and no refuted claim is cited as a warrant;
        the claim surface and the Lean manifest name each other
        exactly and agree on the compiler assumption (skipped with a
        note while lean/ is absent); every tracked or non-ignored
        untracked text file is free of machine-local references (home
        paths, the private temp root, paths into another checkout's
        `.worktrees/` tree; that tree is itself exempt and noted); and
        every tracked or non-ignored
        untracked text file outside the retained copies and the records
        listed in the linter is free of retired conventions paths (the
        thirteen conventions pages and the `nodes/` folder under the
        folder they left on 2026-10-05, now the mathematics root, in a
        plain path, a relative link or a wikilink; the dated note's
        marker block is skipped, and no `<name>.md` page or `nodes/`
        folder at the top of that root may take one of the names). A
        relative markdown link that climbs above the repository root at
        any step is a finding, whatever exists outside the clone.
        Wikilinks are the wiki tool's: the gate's wiki legs fail on a
        stale one.
        Scripts should branch on the exit code rather than parse the
        findings (0 clean, 1 findings).
        """
        # resolve the repository root
        root = resolve_root(path)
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

        Recursively scans every `.md` and `.py` file under `wiki/` and
        `library/`, reports each parsed rational display with its original
        source line and exact direction, and verifies the registered
        repaired and irrational sites. Exit 0 means the rational checks pass
        and the registered sites remain present; exponent expressions and
        unregistered irrational displays are outside this coverage.
        """
        # resolve the repository root
        root = resolve_root(path)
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
        'Run lean/scripts/gate.sh (build, audit, self-test stamp, and kernel'
        ' replay) and refresh its validated-tree receipt (mutually exclusive with'
        ' --lean-if-changed).'
    )
    lean = typer.Option(False, '--lean', help=lean_help)
    # lean-if-changed flag
    lean_if_changed_help = (
        'Run lean/scripts/gate.sh only when the prospective lean/ tree differs'
        ' from the validated-tree receipt lean/.lake/validated.json or a file'
        ' under lean/ outside the build folder is one Git does not track'
        ' (mutually exclusive with --lean).'
    )
    lean_if_changed = typer.Option(
        False,
        '--lean-if-changed',
        help=lean_if_changed_help,
    )
    # lean-partial flag
    lean_partial_help = (
        'With --lean-if-changed, for work in progress: when the Lean leg runs,'
        ' replay only the modules whose source differs from the tree the receipt'
        ' names. Such a run leaves no receipt and is never the gate of a commit;'
        ' it leaves a note lean/.lake/partial.json, on which a later run with this'
        ' flag skips.'
    )
    lean_partial = typer.Option(False, '--lean-partial', help=lean_partial_help)
    # lean-wrapper option
    lean_wrapper_help = (
        'Run lean/scripts/gate.sh, when the Lean leg runs it, through this'
        ' command, such as a lock wrapper, its words split as a shell splits'
        ' them and run from the repository root with the launcher as its'
        ' arguments; it needs --lean or --lean-if-changed and a command'
        ' (default: the launcher runs directly).'
    )
    lean_wrapper = typer.Option(None, '--lean-wrapper', help=lean_wrapper_help)
    # precommit flag
    precommit_help = 'Run pre-commit on working files (on by default).'
    precommit = typer.Option(
        True,
        '--precommit/--no-precommit',
        help=precommit_help,
    )
    # intake flag
    intake_help = (
        'Skip the repository tests, reported SKIPPED, for a merge whose later'
        ' full battery runs them.'
    )
    intake = typer.Option(False, '--intake', help=intake_help)
    # light flag
    light_help = (
        'Run a light battery for a hook run before every commit: the wiki roots'
        ' holding a changed path (every root when a path is gone from one) and'
        ' pre-commit on the changed working files (every one when the'
        ' pre-commit configuration changed), beside the structural and'
        ' reference legs, and the repository tests'
        ' when a changed path is tooling; the library licenses, display gate'
        ' and otherwise the repository tests are reported SKIPPED.'
    )
    light = typer.Option(False, '--light', help=light_help)
    # strict flag
    strict_help = (
        'Fail a leg whose required tool (wiki, pre-commit) is unavailable'
        ' instead of skipping it.'
    )
    strict = typer.Option(False, '--strict', help=strict_help)
    # settled flag
    settled_help = (
        'Fail the problem claims leg on a problem whose provisional standing'
        ' rests on no claim page, instead of counting it as transition debt;'
        ' an open/none problem without a claim page is never counted.'
    )
    settled = typer.Option(False, '--settled', help=settled_help)

    @command(app, 'gate')
    def _gate(
        path: Optional[str] = path,
        lean: bool = lean,
        lean_if_changed: bool = lean_if_changed,
        lean_partial: bool = lean_partial,
        lean_wrapper: Optional[str] = lean_wrapper,
        precommit: bool = precommit,
        intake: bool = intake,
        light: bool = light,
        strict: bool = strict,
        settled: bool = settled,
    ) -> None:
        """Run the repository's non-mathematical gate battery.

        Mathematical evidence is not run. Lean validation is opt-in and a skip
        is reported visibly: ``--lean`` always runs it and refreshes the
        validated-tree receipt (lean/.lake/validated.json); ``--lean-if-changed``
        skips it while the receipt names the prospective lean/ tree and no file
        under lean/ outside the build folder is one Git does not track, and runs
        it otherwise. The receipt is a gate convenience, never an acceptance
        record. With ``--lean-partial`` beside ``--lean-if-changed``, a leg that
        runs replays only the modules whose source differs from the receipt's
        tree: a check of work in progress, which leaves no receipt and is never
        the gate of a commit. With ``--lean-wrapper``, the Lean launcher runs through the
        command it names, such as a lock wrapper, and only when the leg runs
        it, so a lock the wrapper takes is held exactly while the launcher runs.
        With ``--intake``, the repository tests are skipped visibly, for
        a merge whose later full battery runs them. With ``--light``, a light
        battery runs, for a hook run before every commit: the wiki roots
        holding a path a commit made now would change (every root when a path
        is gone from one), and pre-commit on the changed working files (every
        one when the pre-commit configuration changed), beside the structural
        and reference legs, and the repository tests when a changed path is
        tooling (tools/, tests/, scripts/, the pre-commit configuration,
        pyproject.toml or uv.lock); the library licenses, the display gate and
        otherwise the repository tests are skipped visibly. With ``--strict``,
        a leg
        whose required tool (wiki, pre-commit) is unavailable fails instead of
        skipping. With ``--settled``, the problem claims leg fails on a problem
        whose provisional standing rests on no claim page; without it such
        problems are counted and reported. An open/none problem without a claim
        page has the standing zero claims derive and is neither counted nor a
        finding.

        Scripts should branch on the exit code rather than parse the findings
        (0 all requested legs passed, 1 failed legs, 2 command or usage error).
        """
        # validate arguments before running any gate leg
        if lean and lean_if_changed:
            raise typer.BadParameter(
                '--lean and --lean-if-changed are mutually exclusive.'
            )
        # a partial replay starts from a receipt, which only the conditional
        # leg reads
        if lean_partial and not lean_if_changed:
            raise typer.BadParameter(
                '--lean-partial needs --lean-if-changed: the partial replay starts'
                ' from the tree the receipt names.'
            )
        # split the launcher's wrapper as a shell would; a wrapper with no Lean
        # leg to wrap, or one naming no command, would leave the caller believing
        # the launcher runs through it
        if lean_wrapper is not None and not (lean or lean_if_changed):
            raise typer.BadParameter(
                '--lean-wrapper needs --lean or --lean-if-changed: without a Lean'
                ' leg nothing would run through the wrapper.'
            )
        try:
            wrapper = tuple(shlex.split(lean_wrapper or ''))
        except ValueError as e:
            raise typer.BadParameter(f'--lean-wrapper: {e}.') from None
        if lean_wrapper is not None and not wrapper:
            raise typer.BadParameter(
                '--lean-wrapper names no command: the launcher would run without'
                ' a wrapper.'
            )
        # resolve the repository root
        root = resolve_root(path)
        # run the selected gate legs
        legs = tools.core.gate.run_gate(
            root,
            lean=lean,
            lean_if_changed=lean_if_changed,
            lean_partial=lean_partial,
            lean_wrapper=wrapper,
            precommit=precommit,
            intake=intake,
            light=light,
            strict=strict,
            settled=settled,
        )
        # report findings and gate the exit code
        failed = [leg for leg in legs if leg.failed]
        for leg in legs:
            detail = f'  {leg.detail}' if leg.detail else ''
            typer.echo(f'[{leg.state}] {leg.name}{detail}', err=not leg.failed)
        count = len(legs)
        s = 's' if count != 1 else ''
        typer.echo(f'gate: {count} leg{s}, {len(failed)} failed', err=not failed)
        if failed:
            raise SystemExit(1)
        typer.echo('Gate battery passed.')

    return app


def evidence(app: typer.Typer) -> typer.Typer:
    """Register the ``evidence`` command."""
    # repository root option
    path_help = 'Repository root holding the evidence (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # quick flag
    quick_help = (
        'Run the reduced set: skip programs declared full and pass --quick to'
        ' programs that take it (default: the full declared computation).'
    )
    quick = typer.Option(False, '--quick', help=quick_help)
    # lean flag
    lean_help = (
        'Run programs declared lean after the others, one at a time, with the'
        ' Lean toolchain visible (blocked otherwise).'
    )
    lean = typer.Option(False, '--lean', help=lean_help)
    # jobs option
    jobs_help = (
        "Owners running at once; one owner's programs run one after another"
        ' (minimum 1).'
    )
    jobs = typer.Option(4, '--jobs', help=jobs_help)
    # select option
    select_help = (
        'Repository-relative path prefix restricting the run (repeatable; each'
        ' must match an entry point or a program region).'
    )
    select = typer.Option([], '--select', help=select_help)
    # stop-file option
    stop_file_help = (
        'File whose appearance ends the run: nothing new starts, running'
        ' programs are stopped (must not exist at start).'
    )
    stop_file = typer.Option(None, '--stop-file', help=stop_file_help)
    # report option
    report_help = (
        'JSON Lines report (default: tmp/evidence/<UTC stamp>-<full|quick>.jsonl;'
        ' a path inside the repository must be ignored by Git).'
    )
    report = typer.Option(None, '--report', help=report_help)
    # list flag
    list_help = (
        'Print the entry points, their declarations and the program regions'
        ' without a main.py, and run nothing.'
    )
    list = typer.Option(False, '--list', help=list_help)

    @command(app, 'evidence')
    def _evidence(
        path: Optional[str] = path,
        quick: bool = quick,
        lean: bool = lean,
        jobs: int = jobs,
        select: list[str] = select,
        stop_file: Optional[str] = stop_file,
        report: Optional[str] = report,
        list: bool = list,
    ) -> None:
        """Run every evidence entry point and report, gating nothing.

        Finds every `main.py` under an `evidence/` folder of the
        mathematics root or the library, plus programs declared `# evidence: entry`,
        runs each from the repository root with this interpreter, and
        writes a private JSON Lines report under ignored `tmp/evidence/`.
        The default run is each program's full declared computation;
        `--quick` skips programs declared `full` and passes `--quick` to
        programs that take it. Programs declared `manual` or `historical`
        never start; programs declared `lean` run only with `--lean`,
        after the others and one at a time, and the Lean toolchain is
        blocked otherwise. `--jobs` owners run at once, one owner's
        programs one after another. The only stop is the cooperative
        stop file: once it appears nothing new starts, running programs
        are stopped and reported STOPPED, and pending ones SKIPPED. A
        working tree clean at the start is compared at the end; any
        change is a failure of the run. With `--list`, prints the entry
        points, their declarations and the program regions without a
        `main.py`, and runs nothing.

        No gate leg, hook or merge step runs this command. Scripts should
        branch on the exit code rather than parse the lines (0 at least
        one program passed and none failed or stopped, 1 a failure, a
        stopped program or nothing passed, 2 a command or usage error, a
        stop file present at start included).
        """
        # validate arguments before any program starts
        if jobs < 1:
            raise typer.BadParameter('--jobs must be at least 1.')
        # resolve the repository root
        root = resolve_root(path)
        # find the entry points and the program regions none covers
        prefixes = tuple(select)
        try:
            entries, gaps = tools.core.evidence.discover_evidence(root, select=prefixes)
        except ValueError as e:
            raise typer.BadParameter(str(e)) from None
        count = len(entries)
        s = 's' if count != 1 else ''
        gap_count = len(gaps)
        gap_s = 's' if gap_count != 1 else ''
        regions = f'{gap_count} program region{gap_s}'
        # list mode: the entry points, then the gaps, then the counts
        if list:
            for entry in entries:
                tags = [entry.path, entry.kind]
                if entry.declaration:
                    tags.append(f'declared: {entry.declaration}')
                if entry.error:
                    tags.append(f'invalid declaration: {entry.error}')
                if entry.quick_flag:
                    tags.append('takes --quick')
                if entry.pool:
                    tags.append('spawns a worker pool')
                typer.echo('  '.join(tags))
            for gap in gaps:
                programs = ', '.join(gap.programs)
                typer.echo(f'gap: {gap.region}  {programs}')
            typer.echo(
                f'evidence: {count} entry point{s}, {regions} without a main.py',
                err=True,
            )
            return
        # state the mode and the count before anything runs
        mode = 'quick' if quick else 'full'
        starting = f'Running the {mode} evidence set: {count} entry point{s} ...'
        typer.echo(starting, err=True)

        def _echo(result: tools.core.evidence.ProgramResult) -> None:
            """Print one program's line as it lands, under the stream convention."""
            detail = f'  {result.detail}' if result.detail else ''
            line = f'[{result.state}] {result.entry.path}{detail}'
            typer.echo(line, err=not result.failed)

        # run the selected entry points
        report_path = pathlib.Path(report) if report else None
        stop_path = pathlib.Path(stop_file) if stop_file else None
        run = tools.core.evidence.run_evidence(
            root,
            entries,
            gaps,
            jobs=jobs,
            report=report_path,
            stop_file=stop_path,
            quick=quick,
            lean=lean,
            on_result=_echo,
        )
        # report the tree comparison
        if run.tree_changed:
            changed = ', '.join(run.tree_changed)
            typer.echo(f'[FAIL] working tree  changed during the run: {changed}')
        elif not run.tree_checked:
            typer.echo('[NOTE] working tree  dirty at start, not compared', err=True)
        if run.head_moved:
            typer.echo('[NOTE] HEAD moved during the run', err=True)
        # summarize and gate the exit code
        passed = run.count('PASS')
        failed = run.count('FAIL')
        stopped = run.count('STOPPED')
        skipped = run.count('SKIPPED')
        scope = ' (quick run: reduced scope)' if quick else ''
        summary = (
            f'evidence: {count} entry point{s}: {passed} passed, {failed} failed,'
            f' {stopped} stopped, {skipped} skipped; {regions} without a main.py{scope}'
        )
        typer.echo(summary, err=run.passed)
        typer.echo(f'Report written to {run.report}.', err=True)
        if run.failed:
            raise SystemExit(1)
        if run.passed:
            typer.echo('Evidence run passed.')
            return
        typer.echo(f'Evidence run incomplete: {stopped} stopped, {skipped} skipped')
        raise SystemExit(1)

    return app


def lead_audit(app: typer.Typer) -> typer.Typer:
    """Register the ``lead-audit`` command."""
    # repository root option
    path_help = 'Repository root holding the lead pages (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)

    @command(app, 'lead-audit')
    def _lead_audit(
        path: Optional[str] = path,
    ) -> None:
        """Audit the lead pages' metadata keys and vocabulary, gating nothing.

        Finds every lead page -- the `_index.md` of a folder directly
        under a `leads/` folder of the mathematics root, among the
        tracked and non-ignored untracked files -- and prints one line
        per defect: a missing or unknown `research_state` or
        `review_status`, a closed lead whose `desc` does not begin with
        `Closed (<outcome>): ` or an unclosed lead whose `desc` does, a
        `last_reviewed` that is not a calendar date `YYYY-MM-DD`, a target
        field missing or not a nonempty list of distinct positive
        integers, a forbidden key, or frontmatter that is missing or
        invalid. The prose rules are not checked, and nothing is written.

        No gate leg, hook or merge step runs this command. Scripts should
        branch on the exit code rather than parse the lines (0 no
        findings, 1 findings, 2 a command or usage error).
        """
        # resolve the repository root and audit its lead pages
        root = resolve_root(path)
        findings, notes = tools.core.audits.audit_lead_pages(root)
        # report the findings, then the summary, and gate the exit code
        for finding in findings:
            typer.echo(finding)
        for note in notes:
            typer.echo(note, err=not findings)
        if findings:
            raise SystemExit(1)
        typer.echo('Lead audit passed.')

    return app


def license_audit(app: typer.Typer) -> typer.Typer:
    """Register the ``license-audit`` command."""
    # repository root option
    path_help = 'Repository root holding the library cards (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)

    @command(app, 'license-audit')
    def _license_audit(
        path: Optional[str] = path,
    ) -> None:
        """Audit the library cards' license terms and report, gating nothing.

        Finds every library card -- the `_index.md` of a folder at the
        card depth under `library/` at the repository root, among the
        tracked and non-ignored untracked files -- and prints one line
        per defect of its `license` key against the third-party files
        the card folder holds (every file directly in it but its
        markdown pages and `.json` or `.json.gz` records, a
        transcription whose file is not held, and the conversion
        sidecars beside no held file): held files or sidecars without a
        `license`, a mapping for one held file or a scalar for several,
        mapping keys that do not name exactly the held files in byte
        order, a term outside the vocabulary (an SPDX license
        identifier, an unversioned Creative Commons `LicenseRef-CC-*`
        term, `reserved` or `unstated`), a held file or sidecar under a
        term that is not an open license when the holding policy is
        enforced, the term of a PDF disagreeing with its arXiv record, a
        record naming a license URL with no mapping, a record that
        cannot be read (not UTF-8, not JSON or not a JSON object), a
        held PDF with neither its transcription (`<stem>.md` beside it)
        nor a reason in the card's `transcription` key (`book`, `terms`
        or `unreadable`), a reason that does not fit, or frontmatter
        that is missing or invalid. `reserved` terms whose arXiv record
        maps differently are notes, as is a missing `library/`. Nothing
        is written.

        The gate's `library licenses` leg runs the same audit; no hook or
        merge step runs this command. Scripts should branch on the exit
        code rather than parse the lines (0 no findings, 1 findings, 2 a
        command or usage error).
        """
        # resolve the repository root and audit its library cards
        root = resolve_root(path)
        findings, notes = tools.core.audits.audit_library_licenses(root)
        # report the findings, then the notes and the summary as disclosures,
        # and gate the exit code
        for finding in findings:
            typer.echo(finding)
        for note in notes:
            typer.echo(note, err=True)
        if findings:
            raise SystemExit(1)
        typer.echo('License audit passed.')

    return app


def problem_claims(app: typer.Typer) -> typer.Typer:
    """Register the ``problem-claims`` command."""
    # repository root option
    path_help = 'Repository root (default: the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # settled flag
    settled_help = (
        'Fail on a problem whose provisional standing rests on no claim page,'
        ' instead of counting it as transition debt; an open/none problem'
        ' without a claim page is never counted.'
    )
    settled = typer.Option(False, '--settled', help=settled_help)
    # write flag
    write_help = "Set each problem's status and claim to the values its claims derive."
    write = typer.Option(False, '--write', help=write_help)
    # problem option
    problem_help = 'Write and check only this problem folder (repeat for more).'
    problem = typer.Option([], '--problem', metavar='<slug>', help=problem_help)

    @command(app, 'problem-claims')
    def _problem_claims(
        path: Optional[str] = path,
        settled: bool = settled,
        write: bool = write,
        problem: list[str] = problem,
    ) -> None:
        """Check the problem folders and their claim pages against the claims schema.

        Reads every problem page (an index page under the problems tree
        carrying a status) and the claim pages of its ``claims/`` folder, and
        prints one line per defect: a key outside its vocabulary, a claim page
        name that is not ``<YYYY_MM_DD>_<claimant>.md`` (a claimant's same-day
        public pages all take a roman suffix ``_i``, ``_ii``, ...), evidence missing on an
        accepted claim or out of its fixed order, a link without ``url`` first
        or with a kind outside the vocabulary, a partial claim without its
        ``Covers.`` paragraph, a ``Depends on.`` link that is not a wiki page,
        an accepted claim resting on an unaccepted page, or a recorded status
        and claim that the claim pages do not derive. A problem with no claim
        page that stands open with claim none has the standing zero claims
        derive and is neither counted nor a finding; any other standing
        without a claim page is provisional, is counted as transition debt,
        and with ``--settled`` is a finding. With ``--write``, each problem with
        claim pages gets the derived status and claim written into its two
        frontmatter lines before the check. With ``--problem <slug>``
        (repeatable) only the named problem folders are written and checked,
        a batch's scoped check.

        The same check is the ``problem claims`` gate leg. Scripts should
        branch on the exit code (0 no findings, 1 findings, 2 a command or
        usage error).
        """
        # resolve the repository root
        root = resolve_root(path)
        # write the derived standing first, naming each page changed
        if write:
            for page in tools.core.problem_claims.write_derived(
                root, select=tuple(problem)
            ):
                typer.echo(f'wrote {page}', err=True)
        findings, notes = tools.core.problem_claims.lint_problem_claims(
            root, settled=settled, select=tuple(problem)
        )
        # report the findings, then the notes as disclosures, and gate the exit code
        for finding in findings:
            typer.echo(finding)
        for note in notes:
            typer.echo(note, err=True)
        if findings:
            raise SystemExit(1)
        typer.echo('Problem claims check passed.')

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
        (docs/integration_gate.md): resolves the hashes, rehearses the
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
        root = resolve_root(path)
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
        runtime records: `.worktrees/`, `tmp/`, and `wiki/tmp/`
        whole. Clean contribution branches may be pushed. The guard checks each tip's tree, not its history.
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
        root = resolve_root(path)
        # install the pre-push backstop, naming the hook where it landed
        hook, changed = tools.core.hooks.install_pre_push(root)
        if changed:
            typer.echo(f'Wrote {hook}.')
        else:
            typer.echo(f'{hook} is up to date.')

    return app
