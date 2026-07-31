#!/usr/bin/env bash
set -euo pipefail

# Verify-steward profile battery: the read-only commit gates.
# The report/harness live on this node's own seed surfaces; the corpus
# gates below confirm this node introduced no corpus breakage (a break
# it did not introduce is a parked finding, per 04-COMMIT).
tools ledger --check
tools reflint
wiki lint --path=math
