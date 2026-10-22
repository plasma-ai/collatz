"""Command-line interface for ``collatz``."""

from __future__ import annotations

from typing import Any

import typer

from . import cmd

__all__ = ['cli']


def cli(**kwargs: Any) -> None:
    """Run the ``collatz`` CLI."""
    # construct app
    kwargs.setdefault('pretty_exceptions_enable', False)
    app = typer.Typer(name='collatz', **kwargs)
    # version callback
    cmd.version(app)
    # corpus commands
    cmd.ledger(app)
    cmd.reflint(app)
    cmd.display_gate(app)
    cmd.gate(app)
    cmd.evidence(app)
    cmd.lead_audit(app)
    cmd.license_audit(app)
    cmd.problem_claims(app)
    cmd.screen(app)
    # repository commands
    cmd.install_hooks(app)
    # run app
    app()


if __name__ == '__main__':
    cli()
