"""Implements the ``Checker`` evidence harness.

Every claim's ``evidence/main.py`` states what it checks, prints one
line per check, and exits nonzero on any failure. ``Checker`` is that
protocol: named checks accumulate, the summary line says ``ALL CHECKS
PASS`` or names the failures, and ``finish()`` hands back the exit
code for ``sys.exit``.
"""

from __future__ import annotations

import argparse

__all__ = [
    'Checker',
    'evidence_parser',
]


class Checker:
    """Named pass/fail checks with a printed transcript and exit protocol.

    Examples:
        >>> checker = Checker(quiet=True)
        >>> checker.check('arithmetic holds', 1 + 1 == 2)
        True
        >>> checker.passed
        True

    """

    def __init__(self: Checker, *, quiet: bool = False) -> None:
        """Initialize the checker.

        Args:
            quiet: Suppress the per-check transcript lines (the
                summary still prints via ``finish``).

        """
        # bind output mode
        self._quiet = quiet
        # initialize check counters
        self._count = 0
        self._failures: list[str] = []

    @property
    def failures(self: Checker) -> list[str]:
        """Return the names of the failed checks, in check order."""
        return list(self._failures)

    @property
    def passed(self: Checker) -> bool:
        """Return whether at least one check ran and every check passed."""
        return (self._count > 0) and not self._failures

    def check(self: Checker, name: str, ok: bool, detail: str = '') -> bool:
        """Record one named check, echoing ``[ok]`` or ``[FAIL]`` with detail.

        Returns ``ok`` unchanged so call sites can branch on it.
        """
        # record the outcome
        self._count += 1
        if not ok:
            self._failures.append(name)
        # echo the transcript line (detail rides only on failures)
        if not self._quiet:
            tag = 'ok' if ok else 'FAIL'
            suffix = f' -- {detail}' if detail and not ok else ''
            print(f'  [{tag}] {name}{suffix}')
        # return the outcome for call-site branching
        return ok

    def summary(self: Checker) -> str:
        """Return the one-line verdict over every recorded check."""
        # reject an empty run
        if self._count == 0:
            return 'NO CHECKS RUN (0 checks)'
        # pluralize the check count
        s = 's' if self._count != 1 else ''
        # render the verdict
        if self.passed:
            return f'ALL CHECKS PASS ({self._count} check{s})'
        names = ', '.join(self._failures)
        return f'FAILURES ({len(self._failures)} of {self._count} check{s}): {names}'

    def finish(self: Checker) -> int:
        """Print the summary and return the process exit code (0 pass, 1 fail)."""
        # print the verdict
        summary = self.summary()
        print(summary)
        # return the exit code
        return 0 if self.passed else 1


def evidence_parser(description: str, *, quick: bool = True) -> argparse.ArgumentParser:
    """Return the standard ``evidence/main.py`` argument parser.

    Ships the ``--quick`` flag (reduced ranges for a fast pass; the
    default run is the full check) when ``quick`` is set, so evidence
    entry points expose one uniform surface.
    """
    # construct the parser
    parser = argparse.ArgumentParser(description=description)
    # register the quick flag
    if quick:
        parser.add_argument(
            '--quick',
            action='store_true',
            help='run reduced ranges (the default run is the full check)',
        )
    # return the parser
    return parser
