"""Full deterministic diagnostic evidence for numerical completion.

The five claim entry points separately check their exact statements.
This entry point checks the bounded two-wait, nearby-prefix, scaled-prefix,
conditional-admission and finite-orbit experiments. Expected runtime: minutes.
"""
import sys

from tools import Checker, evidence_parser
from util import checks

evidence_parser(__doc__, quick=False).parse_args()
checker = Checker()
try:
    checks.diagnostics(checker)
except Exception as error:
    checker.check('diagnostic evidence completed', False, str(error))
sys.exit(checker.finish())
