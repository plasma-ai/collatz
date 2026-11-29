#!/usr/bin/env python3
"""Behavioural test of the helper the frozen evidence imports.

The evidence page says "Exit status 0 means every check passed." The
helper's source is outside the read set, so this program does not read it:
it imports Checker from the frozen checkout's interpreter and observes what
finish() returns after all-passing checks and after one failing check.
"""

import sys

from tools import Checker

passing = Checker()
passing.check("grader probe: true", True, "")
status_pass = passing.finish()

failing = Checker()
failing.check("grader probe: true", True, "")
failing.check("grader probe: false", False, "deliberate failure")
status_fail = failing.finish()

print(f"finish() after all-passing checks: {status_pass}")
print(f"finish() after one failing check: {status_fail}")
sys.exit(0 if (status_pass == 0 and status_fail != 0) else 1)
