#!/usr/bin/env bash
# selftest_digest.sh -- print the digest of the audited surface.
#
# The audit self-test proves the audit's refusals against the live
# toolchain; its verdict is only as fresh as the surface it ran over.
# This helper digests exactly that surface -- the audit's own source,
# the toolchain and mathlib pins, the harness, and the fixtures -- so
# the stamp the self-test writes can be checked mechanically by the
# gate: a digest mismatch means something the self-test vouches for
# has moved since it last passed.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

cd "$LEAN_DIR"
{
  find Audit -name '*.lean' -type f
  echo lean-toolchain
  echo lakefile.toml
  echo lake-manifest.json
  echo scripts/audit_selftest.sh
  find scripts/selftest -name '*.lean' -type f
} | sort | xargs shasum -a 256 | shasum -a 256 | cut -d' ' -f1
