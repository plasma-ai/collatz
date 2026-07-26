"""Implements `tools` commands."""

from __future__ import annotations

import pathlib
from typing import Optional

import typer

import tools
import tools.core.ledger
import tools.core.reflint
from tools.constants import LEDGER_FILE, MATH_DIR

from ..utils import command

__all__ = [
    'version',
    'ledger',
    'reflint',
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
        """Tools command-line interface for the Collatz corpus."""

    return app


def ledger(app: typer.Typer) -> typer.Typer:
    """Register the ``ledger`` command."""
    # math root option
    path_help = 'Math root holding the claim tree (default: math/ under the cwd).'
    path = typer.Option(None, '--path', help=path_help)
    # check flag
    check_help = 'Report staleness without writing (exit 1 when stale).'
    check = typer.Option(False, '--check', help=check_help)

    @command(app, 'ledger')
    def _ledger(
        path: Optional[str] = path,
        check: bool = check,
    ) -> None:
        """Regenerate the claim ledger from claim frontmatter.

        Scans the math root for claim folders and rewrites its
        `lemmas.md` (one row per claim), preserving the existing
        file's frontmatter. An empty corpus yields a valid empty
        ledger. With --check, reports staleness without writing;
        scripts should branch on the exit code (0 current, 1 stale).
        """
        # resolve the math root
        root = _resolve_math_root(path)
        # check mode: report staleness without writing
        if check:
            content = tools.core.ledger.generate_ledger(root)
            target = root / LEDGER_FILE
            current = target.is_file() and (
                target.read_text(encoding='utf-8') == content
            )
            if not current:
                typer.echo(f'{LEDGER_FILE} is stale (run `tools ledger` to apply).')
                raise SystemExit(1)
            typer.echo(f'{LEDGER_FILE} is up to date.')
            return
        # regenerate the ledger
        changed = tools.core.ledger.write_ledger(root)
        if changed:
            typer.echo(f'Wrote {LEDGER_FILE}.')
        else:
            typer.echo(f'{LEDGER_FILE} is up to date.')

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

        Checks that relative markdown path references resolve
        (including plain cross-root links), that generated files
        regenerate to an empty diff, and that tier-2 claims and the
        lean manifest name each other exactly (skipped with a note
        while lean/ is absent). Scripts should branch on the exit
        code rather than parse the findings (0 clean, 1 findings).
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


# ------ helper functions


def _resolve_math_root(path: Optional[str]) -> pathlib.Path:
    """Resolve the math root from ``--path`` or the cwd default.

    An explicit ``path`` must name an existing directory; the default
    is ``math/`` under the current working directory.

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
