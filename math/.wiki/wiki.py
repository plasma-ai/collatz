"""Math wiki hook: regenerate the claim ledger around every sweep."""

from __future__ import annotations

from typing import Optional

from wiki import Wiki

import tools.core.ledger
from tools.constants import LEDGER_FILE

__all__ = ['MathWiki']


class MathWiki(Wiki):
    """Wiki that regenerates ``lemmas.md`` before the normal sweep."""

    def update(
        self: MathWiki,
        name: Optional[str] = None,
        *,
        prune: bool = False,
        check: bool = False,
    ) -> list[str]:
        """Update wiki files, regenerating the claim ledger first.

        A dry run (``check``) writes nothing; a stale ledger then
        reports as a file the run would update.
        """
        # regenerate the ledger before the sweep (dry runs never write)
        # NOTE: _root is the base class's resolved wiki root; the hook
        # surface exposes no public accessor for it
        if not check:
            tools.core.ledger.write_ledger(self._root)
        # run the normal sweep
        result = super().update(name, prune=prune, check=check)
        # report a stale ledger on dry runs without writing it
        if check:
            content = tools.core.ledger.generate_ledger(self._root)
            path = self._root / LEDGER_FILE
            current = path.is_file() and (path.read_text(encoding='utf-8') == content)
            if not current and LEDGER_FILE not in result:
                result.append(LEDGER_FILE)
        return result
