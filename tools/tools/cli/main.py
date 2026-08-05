"""Command-line interface for ``tools``."""

from __future__ import annotations

from typing import Any

import typer

from . import cmd

__all__ = ['cli']


def cli(**kwargs: Any) -> None:
    """Run the ``tools`` CLI."""
    # construct app
    kwargs.setdefault('pretty_exceptions_enable', False)
    app = typer.Typer(name='tools', **kwargs)
    # version callback
    cmd.version(app)
    # corpus commands
    cmd.ledger(app)
    cmd.reflint(app)
    cmd.display_gate(app)
    cmd.gate(app)
    cmd.screen(app)
    # repository commands
    cmd.install_hooks(app)
    # run app
    app()


if __name__ == '__main__':
    cli()
