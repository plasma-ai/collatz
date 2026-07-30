#!/bin/sh
set -eu

root=${1:-.}
py=${2:-python3}
pin=bfee10d38d829b5326df0e757213070aea9bde8d
lot=math/g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/lot4-author.XXXXXX")
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

check_one() {
    rel=$1
    blob=$2
    saved=$3
    git -C "$root" show "$pin:$lot/$rel" > "$tmp/$saved"
    got=$(git -C "$root" hash-object "$tmp/$saved")
    kept=$(git -C "$root" hash-object "$here/author/$saved")
    test "$got" = "$blob"
    test "$kept" = "$blob"
    printf 'BLOB MATCH %s %s\n' "$blob" "$rel"
}

check_one _index.md 107c382a1a78a701cb4351aeb9577e79261c2a34 lead_index.md
check_one evidence/_index.md 7d383ce154750dfb1b9a465ae4cc367b87f08dc0 evidence_index.md
check_one evidence/main.py 70096badbfdad584438b7fc0274e521366284b52 main.py
check_one evidence/adversarial.py df4a3bb9b81fe8051877cf34142c89f6ab0d899c adversarial.py
check_one evidence/window_census.py c42934cccc583abbaeaf1fbea0293540bb645ef7 window_census.py

"$py" "$tmp/main.py"
"$py" "$tmp/adversarial.py" --out "$tmp/adversarial.json"
"$py" "$tmp/window_census.py" "$tmp/window_census.json"

test -s "$tmp/adversarial.json"
test -s "$tmp/window_census.json"
printf 'AUTHOR BASELINE COMPLETE: five blobs matched and three programs ran\n'
