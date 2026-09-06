# Scripts

Standalone helpers worth keeping for future repository work: inspections,
imports, conversions, maintenance, and exploratory utilities spanning topics. A
narrow purpose is enough; a session-specific scratch artifact is not.

Each script explains its purpose, invocation, dependencies, and inputs. Use
configurable paths and write ordinary run output to ignored `tmp/`. A reader
should be able to use it without knowing the session that produced it.

Use these boundaries:

- Shared mathematical code, package APIs, maintained commands, generators, and
  required checks belong in `tools/`.
- Code needed to reproduce a particular result belongs with its claim or
  research topic in `collatz/`.
- Disposable experiments and temporary repairs belong in ignored scratch.
- Helpers that require Fractal belong under `expedition/`.

Promote useful generated data into a claim's evidence deliberately when it is
needed for verification. Keeping a script does not make its cached output a
mathematical warrant. Run checks appropriate to each script; `tools gate` does
not automatically test every standalone helper.
