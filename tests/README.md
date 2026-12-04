# Repository tests

`tests/` holds every test of the repository's tooling and of its repository-wide
checks. No test here runs mathematical evidence: a claim's `evidence/main.py` is
run on its own ([docs/evidence.md](../docs/evidence.md) "Local executable
evidence").

## What the suite covers

- `test_core/` tests the modules of `tools/core/`, one test module for each: the
  ledger, the reference linter, the display gate, the gate battery, the evidence
  runner, the problem claims check, the merge screen, the audits, the file
  helpers, the checker harness and the exact arithmetic (maps, orbits, words,
  dyadic numbers, logarithms). `test_problem_tags.py` tests the closed tag
  vocabulary of problem pages.
- `test_cli/` runs the installed `collatz` console script end to end, the
  pre-push hook that `collatz install-hooks` writes included. The hook module
  `tools/core/hooks.py` has no test module of its own.
- `test_claim_carry_forward.py` and `test_lean_comment_only.py` test the two
  programs under `scripts/`. `test_lean_coverage_pathspec.py` checks that the
  pathspec in [docs/verification.md](../docs/verification.md) lists exactly the
  Lean build inputs. `test_lean_workflow.py` tests the Lean workflow scripts on
  scratch projects, with a stub in place of Lake.
- `test_gate_boundaries.py` tests which files the gate's pre-commit leg covers.
  `test_precommit_excludes.py` tests the exclude that keeps the hooks off files
  they must not rewrite, and `test_precommit_layout.py` the hook that refuses a
  file outside the top-level layout.
- `test_import.py`, `test_root_namespace.py` and `test_temporary_folder.py` test
  the package's identity, that no module at the repository root shadows the wiki
  tool or the standard library, and the suite's own refusal below.

The doctests of `tools/` are collected with the suite.

## Running it

From the repository root, in the environment that
`uv sync --locked --group test --group lint --group type` installs:

```sh
uv run --no-sync python -m pytest -c pyproject.toml -q
```

This is the command the gate's `pytest` leg runs. `pyproject.toml` sets the
options `--doctest-modules -n 4`, so the run uses four workers, and limits
collection to `tests/` and `tools/`. To run one module, name it:
`uv run --no-sync python -m pytest tests/test_core/test_ledger.py`.

- **Git LFS.** The suite needs `git-lfs` on `PATH`: the console-script tests
  drive the generated pre-push hook through real pushes.
- **The console script.** The tests under `test_cli/` are skipped when no
  `collatz` script is installed.
- **The temporary folder.** The suite refuses to run when pytest's temporary
  folder lies inside a Git checkout, since test fixtures would then find that
  repository. Unset `TMPDIR` and pass no `--basetemp` inside a checkout.
- **Duration.** The guides state no figure for the suite alone.

## How the packages chain their imports

Each test module lists its tests in `__all__`. Each package imports its modules
with `from .<module> import *`: `tests/__init__.py` imports the two packages
`test_cli` and `test_core` and each test module beside them, and
`test_cli/__init__.py` and `test_core/__init__.py` import their own modules. The
import lines are in alphabetical order. `tests/_helpers.py` holds the builders
of scratch trees that several modules share. `tests/conftest.py` holds the
refusal of a temporary folder inside a checkout, and
`tests/test_cli/conftest.py` the helpers that find and run the console script.

## Adding a test

1. Put the test where its subject is: `test_core/test_<module>.py` for a module
   of `tools/core/`, `test_cli/test_tools_commands.py` for a command of the
   console script, and `tests/test_<subject>.py` for a script or a
   repository-wide check.
2. List its tests in `__all__`.
3. Add its import line to the package's `__init__.py`, in alphabetical order.
4. Run the module, then the checks of the tooling from the repository root:
   `uv run --no-sync ruff check tools tests`,
   `uv run --no-sync ruff format --check tools tests` and
   `uv run --no-sync pyright` ([tools/README.md](../tools/README.md)).
