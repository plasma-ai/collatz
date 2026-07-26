#!/usr/bin/env python3
"""L253 attack leg B (original design): the append-law wording gap
demonstrated with an explicit counterexample, and the stale
machine-check note pinned against the committed sources.

CONCERN 1 (append-law wording). The statement as originally filed
said "GENERAL APPEND LAW: appending a trailing letter to any realized
INTO-1 word gives a realized word with rho' = q rho + 2^E and
v_0' = v_0" -- the appended letter's value was not pinned (the routed
repair pins it to s = v_2(q + c) with admitting scope). Three separated facts decide what the
wording may and may not claim:

  (a) THE UNPINNED READING IS FALSE. Appending a letter e means the
      new word w || (e); realized INTO-1 readings of w || (e) are
      found by the backward walk. WITNESS at (q, c) = (3, +1): the
      realized INTO-1 word w = (2) (the anchor loop, v_0 = 1)
      appended with e = 8 gives (2, 8), which IS realized INTO-1 --
      but from v_0' = 113 != 1 = v_0 (the backward walk rethreads
      through 85 instead of 1). So without pinning e to the loop
      letter s = v_2(q + c), the law's "v_0' = v_0" clause is FALSE.
      This leg scans all fenced chains x letters e <= 14 and verifies
      v_0 is preserved EXACTLY when e = s (rethread witnesses exist
      and every one changes v_0).
  (b) THE TRANSFORM IS LETTER-BLIND: rho' = q rho + 2^E holds as
      affine word algebra for EVERY divisibility-legal appended
      letter (via the v_end-general margin identity
      q^r v_0 = 2^E v_end - c rho) -- so no numeric rho counterexample
      exists on any reading; the failure of the unpinned reading is
      exactly at v_0 preservation.
  (c) INTO-1 PRESERVATION IS ADMITTING-ONLY: the forced trailing
      letter at the anchor lands at (q + c)/2^{v_2(q+c)}, equal to 1
      exactly at loop-admitting pairs; at (7, -1), (11, +1), (13, -1)
      the appended chain is realized but not INTO-1.

  Disposition: law substantively TRUE with the letter pinned to
  s = v_2(q + c) (which the anchor's exact-letter forward read
  forces); as WORDED, the unpinned reading has the (2, 8) witness
  against v_0' = v_0. Routed fix: pin the letter and the admitting
  scope in the wording.

CONCERN 2 (stale machine-check note): clause (ii) says
"(machine-checked t = 1..8)"; the committed evidence runs the corner
family at T_MAX = 4 (quick) / 12 (full) -- the note matched NEITHER
mode (benign direction: full covers 1..12 > 1..8). The routed repair
replaced the note with the actual ranges; this leg reads both
committed sources and pins the REPAIRED agreement, failing when
either side is edited, forcing re-adjudication.

Runtime < 1 s. Deterministic, stdlib only.
"""

import re
import sys
from pathlib import Path

CLAIM_DIR = Path(__file__).resolve().parents[2]


def v2(n):
    return (n & -n).bit_length() - 1


def walk(word, q, c):
    """Backward walk of an ORBIT-ordered word from the anchor 1 with
    exact letters; returns (v_0, E, rho) or None (INTO-1 reading)."""
    v = 1
    for e in reversed(word):
        num = v * (1 << e) - c
        if num % q:
            return None
        v = num // q
        if v <= 0 or v % 2 == 0 or v2(q * v + c) != e:
            return None
    E, r = sum(word), len(word)
    return v, E, c * ((1 << E) - q ** r * v)


def rho_general(word, q, c, v0, v_end):
    """v_end-general margin identity q^r v_0 = 2^E v_end - c rho."""
    E, r = sum(word), len(word)
    return c * ((1 << E) * v_end - q ** r * v0)


def enumerate_into1(q, c, r_max, e_cap, letter_max):
    """All realized INTO-1 chains (v_0, E, word) within the fence."""
    out = []
    frontier = [(1, 0, ())]
    for _ in range(r_max):
        nxt = []
        for v, E, w in frontier:
            for e in range(1, letter_max + 1):
                if E + e > e_cap:
                    break
                num = v * (1 << e) - c
                if num % q:
                    continue
                u = num // q
                if u <= 0 or u % 2 == 0 or v2(q * u + c) != e:
                    continue
                nxt.append((u, E + e, (e,) + w))
        frontier = nxt
        out.extend(frontier)
    return out


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # (a) the unpinned reading and its witness
    ok_pin = True
    rethreads = []
    for q, c in ((3, 1), (3, -1), (5, -1)):
        s = v2(q + c)
        base = enumerate_into1(q, c, r_max=3, e_cap=12, letter_max=12)
        base.append((1, 0, ()))   # the empty word's chain is 1 itself;
        # its single-letter appends are the words (e)
        for v0, E, w in base:
            for e in range(1, 15):
                res = walk(w + (e,), q, c)
                if res is None:
                    continue
                v0p = res[0]
                if e == s:
                    ok_pin &= v0p == v0   # the true append preserves v_0
                elif v0p == v0:
                    ok_pin = False        # unpinned reading would be OK
                else:
                    rethreads.append((q, c, w, e, v0, v0p))
    check('(a) v_0 preservation holds EXACTLY at the loop letter '
          'e = s on every fenced chain (3,+1)/(3,-1)/(5,-1); every '
          'e != s realized reading rethreads to a DIFFERENT v_0 '
          '(%d rethread witnesses)' % len(rethreads), ok_pin)
    witness = ((3, 1, (2,), 8, 1, 113) in rethreads
               or any(w == (2,) and e == 8 and vp == 113
                      for _, _, w, e, _, vp in rethreads))
    check('(a) the explicit witness stands: at (3, +1), w = (2) '
          '(v_0 = 1) appended with e = 8 is realized INTO-1 from '
          'v_0\' = 113 != 1 -- the unpinned wording\'s v_0\' = v_0 '
          'clause is FALSE', witness)

    # (b) letter-blind transform
    ok_blind, n_checked = True, 0
    for q, c in ((3, 1), (3, -1), (5, -1), (7, -1), (11, 1), (13, -1)):
        for v0, E, w in enumerate_into1(q, c, 3, 10, 10)[:40]:
            rho = rho_general(w, q, c, v0, 1)
            for e in range(1, 9):
                if (q + c) % (1 << e):
                    continue
                land = (q + c) >> e
                rho2 = rho_general(w + (e,), q, c, v0, land)
                ok_blind &= rho2 == q * rho + (1 << E)
                n_checked += 1
    check('(b) rho\' = q rho + 2^E is LETTER-BLIND (v_end-general '
          'margin identity, %d appends incl. non-admitting pairs): '
          'the unpinned reading has no rho counterexample -- the gap '
          'is exactly v_0 preservation' % n_checked,
          ok_blind and n_checked > 50)

    # (c) INTO-1 preservation is admitting-only
    ok_into = True
    for q, c, admitting in ((3, 1, True), (5, -1, True), (15, 1, True),
                            (7, -1, False), (11, 1, False),
                            (13, -1, False)):
        s = v2(q + c)
        ok_into &= (((q + c) >> s) == 1) == admitting
    check('(c) the forced append lands at (q+c)/2^v_2(q+c): equal to '
          '1 exactly at loop-admitting pairs -- INTO-1 preservation '
          'is admitting-only', ok_into)

    # concern 2: the machine-check note, re-adjudicated after the
    # routed repair (the stale "t = 1..8" was replaced by the actual
    # mode ranges) -- the pin now holds the REPAIRED state and fails
    # if either side drifts again
    stmt = (CLAIM_DIR / '_index.md').read_text()
    ev = (CLAIM_DIR / 'evidence/main.py').read_text()
    m = re.search(r'T_MAX = (\d+) if arguments\.quick else (\d+)', ev)
    check('statement no longer carries the stale "machine-checked '
          't = 1..8" note',
          'machine-checked t = 1..8' not in stmt)
    check('statement note pins the actual ranges (t <= 4 quick, '
          't <= 12 full) and the evidence runs exactly those '
          '(T_MAX = 4/12) -- this pin fails when either side is '
          'edited, forcing re-adjudication',
          'machine-checked t <= 4 in the evidence\'s quick mode, '
          't <= 12' in stmt.replace('\n  ', ' ')
          and m is not None
          and (m.group(1), m.group(2)) == ('4', '12'))

    print('leg B verdict:',
          'WORDING GAP PROVED (WITNESS 113), NOTE RANGES PINNED'
          if failures == 0 else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
