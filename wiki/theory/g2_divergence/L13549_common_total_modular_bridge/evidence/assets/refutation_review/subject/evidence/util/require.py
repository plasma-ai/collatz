"""The failure signal shared by the certificate modules.

Each certificate states its obligations as require(condition) calls. A failed
obligation raises CertificateFailure, also under python -O, and the entry
point records it as a failed check.
"""

from __future__ import annotations


class CertificateFailure(Exception):
    """An obligation of a certificate does not hold."""


def require(condition: object, detail: object = None) -> None:
    """Raise CertificateFailure unless the condition holds."""
    if not condition:
        raise CertificateFailure('obligation failed' if detail is None else f'obligation failed: {detail!r}')
