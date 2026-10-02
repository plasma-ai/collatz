#!/usr/bin/env python3
"""Reviewer leg 5: clause (iv) fidelity arithmetic and the s_1 convention.

(iv) restates L498's r3 = R^(1/65), R = 65^65/(24^24 41^41), r3 <
1932/1000.  Check by exact integers: R < (1932/1000)^65,
R > (19319/10000)^65 (L498's isolating interval), R < 2^65, and
19/10 < 19319/10000 (the two-sided display is nonempty).

Also: the statement's s_1 = f(1) - f(0) = 0, versus the evidence's
word_prefix() whose first letter is 1 (its accumulator starts from
nu(0) = 0 rather than the definition's nu(0) = 1); confirm that the
evidence never consumes word[0] by rebuilding its legs' inputs with
word[0] forced to the statement's value and comparing outputs.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author  # noqa: E402
from indep_blocks import word, f_floor  # noqa: E402

ok = True


def chk(name, cond):
    global ok
    ok &= bool(cond)
    print('  [%s] %s' % ('ok' if cond else 'FAIL', name))


num = 65 ** 65
den = 24 ** 24 * 41 ** 41
chk('L498 (c): 65^65 < 2^65 * 24^24 * 41^41  (R < 2^65)', num < (1 << 65) * den)
chk('r3 < 1932/1000: 65^65 * 1000^65 < 1932^65 * 24^24 * 41^41',
    num * 1000 ** 65 < 1932 ** 65 * den)
chk('r3 > 19319/10000: 65^65 * 10000^65 > 19319^65 * 24^24 * 41^41',
    num * 10000 ** 65 > 19319 ** 65 * den)
chk('19/10 < 19319/10000 (lower rate below upper rate)', 19 * 10000 < 19319 * 10)

# s_1 convention
for m in (3, 5):
    s_stmt = word(m, 12)
    s_evid = author.word_prefix(m, 12)
    print('  info m=%d statement s_1..s_12 = %s' % (m, s_stmt))
    print('  info m=%d evidence  s_1..s_12 = %s' % (m, s_evid))
    chk('m=%d: statement s_1 = f(1)-f(0) = 0' % m, s_stmt[0] == 0 and f_floor(m, 1) == 0)
    chk('m=%d: evidence word_prefix first letter is 1 (differs from statement s_1)' % m,
        s_evid[0] == 1)
    chk('m=%d: agree on s_2..s_12' % m, s_stmt[1:] == s_evid[1:])
    # nu(0) by the definition: least a >= 0 with m^a > 1 is 1
    chk('m=%d: nu(0) = 1 by the definition (m^0 = 1 is not > 2^0)' % m,
        min(a for a in range(5) if m ** a > 1) == 1)
    # evidence's counts never read word[0]: survivor_counts uses word[1..]
    orig = author.word_prefix
    try:
        author.word_prefix = lambda mm, n: [0] + orig(mm, n)[1:]
        c_fixed = author.survivor_counts(m, 80)
    finally:
        author.word_prefix = orig
    chk('m=%d: survivor_counts unchanged when word[0] is set to the statement value' % m,
        c_fixed == author.survivor_counts(m, 80))
print('ALL OK' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
