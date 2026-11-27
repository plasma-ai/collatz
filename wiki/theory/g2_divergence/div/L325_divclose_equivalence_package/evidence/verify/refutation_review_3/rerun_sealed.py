#!/usr/bin/env python3
"""Sealed rerun of the frozen L325 evidence program.

Runs the author's ``evidence/main.py`` from a frozen extraction so that
every module it imports comes from that extraction or from third-party
packages, never from a live repository checkout.

The frozen ``tools`` package imports ``wiki.core.format`` at module level
(``core/ledger.py``, ``core/screen.py``) but uses it only inside function
bodies that the L325 checks never call. The extraction does not supply
``wiki.core``. This runner therefore:

1. removes from ``sys.path`` every entry that is a repository checkout
   root (a directory holding both ``tools/`` and ``wiki/`` that is not the
   extraction itself);
2. installs an empty ``wiki.core.format`` module in ``sys.modules``, so an
   accidental call into it raises ``AttributeError`` instead of silently
   reading live code;
3. puts the extraction root first on ``sys.path`` and runs ``main.py`` as
   ``__main__`` with the given flags;
4. after the run, fails if any imported module file lies outside the
   extraction and outside the interpreter's own library and
   site-packages directories.

Usage (from any directory, at nice 10):

    nice -n 10 <python> -B rerun_sealed.py <subject_root> [--quick]

``<python>`` must provide the third-party packages ``tools`` imports
(``typer``, ``yaml``). Exit status is the evidence program's status, or 3
if the import closure escaped the extraction.
"""

import os
import runpy
import sys
import sysconfig
import types

MAIN = (
    'wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/'
    'evidence/main.py'
)


def is_checkout_root(path, subject_root):
    """Return whether ``path`` looks like a repository checkout root."""
    real = os.path.realpath(path or os.getcwd())
    if real == subject_root:
        return False
    return os.path.isdir(os.path.join(real, 'tools')) and os.path.isdir(
        os.path.join(real, 'wiki')
    )


def main():
    subject_root = os.path.realpath(sys.argv[1])
    flags = sys.argv[2:]
    # drop live checkout roots and the script directory's neighbors
    removed = [p for p in sys.path if is_checkout_root(p, subject_root)]
    sys.path[:] = [p for p in sys.path if p not in removed]
    sys.path.insert(0, subject_root)
    # stub the one unsupplied package the frozen tools import
    wiki = types.ModuleType('wiki')
    wiki.__path__ = []
    core = types.ModuleType('wiki.core')
    core.__path__ = []
    fmt = types.ModuleType('wiki.core.format')
    core.format = fmt
    wiki.core = core
    sys.modules.update({'wiki': wiki, 'wiki.core': core, 'wiki.core.format': fmt})
    print(f'sealed: removed {len(removed)} checkout root(s) from sys.path')
    # run the frozen evidence program as __main__
    sys.argv = [os.path.join(subject_root, MAIN)] + flags
    status = 0
    try:
        runpy.run_path(sys.argv[0], run_name='__main__')
    except SystemExit as stop:
        status = stop.code if isinstance(stop.code, int) else 1
    # audit the import closure
    allowed = [subject_root] + [
        os.path.realpath(sysconfig.get_paths()[key])
        for key in ('stdlib', 'platstdlib', 'purelib', 'platlib')
    ]
    escaped = []
    runner = os.path.realpath(__file__)
    for name, module in sorted(sys.modules.items()):
        path = getattr(module, '__file__', None)
        if path is None or os.path.realpath(path) == runner:
            continue
        real = os.path.realpath(path)
        if not any(real.startswith(root + os.sep) for root in allowed):
            escaped.append(name)
    tools_file = os.path.realpath(sys.modules['tools'].__file__)
    print(f'sealed: tools from extraction: {tools_file.startswith(subject_root + os.sep)}')
    print(f'sealed: modules outside extraction and interpreter paths: {escaped}')
    if escaped or not tools_file.startswith(subject_root + os.sep):
        return 3
    return status


if __name__ == '__main__':
    sys.exit(main())
