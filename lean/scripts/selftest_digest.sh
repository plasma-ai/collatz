#!/usr/bin/env bash
# selftest_digest.sh -- print the digest of the audited surface.
#
# The audit self-test proves the audit's refusals against the live
# toolchain; its verdict is only as fresh as the surface it ran over.
# This helper digests exactly that surface -- the audit's own source,
# the toolchain and mathlib pins, the self-test harness, and its
# fixtures. The gate and this digest helper are not refusal inputs.
# The stamp the self-test writes can be checked mechanically by the
# gate: a digest mismatch means something the self-test vouches for
# has moved since it last passed.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

# Use shasum where it exists (macOS) and sha256sum elsewhere (coreutils).
if command -v shasum >/dev/null 2>&1; then
    SHA256=(shasum -a 256)
else
    SHA256=(sha256sum)
fi

cd "$LEAN_DIR"
{
    find Audit -name '*.lean' -type f
    echo lean-toolchain
    echo lakefile.toml
    echo lake-manifest.json
    echo scripts/audit_selftest.sh
    find scripts/selftest -name '*.lean' -type f
} | LC_ALL=C sort | xargs "${SHA256[@]}" | "${SHA256[@]}" | cut -d' ' -f1
