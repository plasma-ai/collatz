#!/usr/bin/env python3
"""Independent exact audit of the repaired E2 sawtooth materialization.

Does not import materialize.py.  It regenerates the word with Fraction-valued
peak thresholds (rather than the source's floats), compares all 200,000 bytes,
and rechecks W1--W6 and every registered pin.  Exit 0 iff all checks pass.
"""
from fractions import Fraction
from hashlib import sha256
from math import gcd
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
H = 200_000
XR = 27
W = 2
L = 35
# The tracked copy of the schedule word; the recomputed word must equal its bytes.
TRACKED = HERE.parent / 'e4_res_composition' / 'assets' / 'schedule.bin'

checks = {}
def check(name, condition, detail):
    checks[name] = bool(condition)
    print(('PASS ' if condition else 'FAIL ') + name + ': ' + detail)

# Independent generator: Fraction replaces the source float peak_bits.
def generate():
    out = bytearray()
    peak_level = Fraction(6)
    p3 = p2 = 1
    odd_count = 0
    peaks = []
    troughs = []
    while len(out) < H:
        shift = 1 << (peak_level.numerator // peak_level.denominator)
        while p3 <= p2 * shift:
            cap = max(2, ((p3 * XR) // p2).bit_length() - 1)
            out.extend(b'\x01' * cap)
            p2 <<= cap
            odd_count += cap
            p3 *= 3 ** cap
            out.append(0)
            p2 <<= 1
        peaks.append((odd_count, len(out)))
        apx = (p3 // p2).bit_length()
        while p3 > p2 * (1 << W):
            out.append(0)
            p2 <<= 1
        troughs.append((odd_count, len(out)))
        out.extend(b'\x01\x00')
        p2 <<= 2
        odd_count += 1
        p3 *= 3
        peak_level = max(peak_level * Fraction(5, 4), Fraction(apx + 4))
    return bytes(out[:H]), peaks, troughs

word_disk = (HERE / 'schedule.bin').read_bytes()
word, peaks, troughs = generate()
word_hash = sha256(word_disk).hexdigest()
check('schedule length', len(word_disk) == H, str(len(word_disk)))
check('independent regeneration byte equality', word == word_disk,
      f'generated={len(word)} disk={len(word_disk)}')
check('word equals the tracked schedule.bin', word == TRACKED.read_bytes(), TRACKED.name)

# W1 and completed-cycle census.
completed_troughs = [(o,n) for o,n in troughs if n <= H]
tame = sum(3**o <= 2**(n+W) for o,n in completed_troughs)
check('W1 and 23 completed cycles', tame == len(completed_troughs) == 23,
      f'tame={tame}, completed={len(completed_troughs)}')

# W2.
w2 = 0
strict = True
for (o1,n1),(o2,n2) in zip(peaks, peaks[1:]):
    if n2 > H:
        break
    w2 += 1
    strict &= 3**o2 * 2**n1 > 3**o1 * 2**n2
# Number of peaks participating is comparisons+1.
check('W2 strict escape across 23 peaks', strict and w2 + 1 == 23,
      f'peak_count={w2+1}')

# W3: direct exhaustive windows, not gap proxy.
windows = H-L+1
clean_starts = []
for s in range(windows):
    seg = word_disk[s:s+L]
    if b'\x00\x00' not in seg and b'\x01\x01\x01' not in seg:
        clean_starts.append(s)
check('W3 all length-35 windows', windows == 199_966 and not clean_starts,
      f'checked={windows}, clean={len(clean_starts)}')

# W4: correct pre-step count; compute the legacy post-*3 count as a negative
# control proving the repair is load-bearing.
def low_counts(prestep):
    p3 = p2 = 1
    c4 = c16 = 0
    for bit in word_disk:
        if bit:
            if prestep:
                c4 += p3 <= 4*p2
                c16 += p3 <= 16*p2
                p3 *= 3
            else:
                p3 *= 3
                c4 += p3 <= 4*p2
                c16 += p3 <= 16*p2
        p2 <<= 1
    return c4,c16
pre = low_counts(True)
legacy = low_counts(False)
# exact floor(H^(1/9))
r = 0
while (r+1)**9 <= H:
    r += 1
budgets = (5*4*XR*r, 5*16*XR*r)
check('W4 repaired pre-step counts', pre == (82,196), f'counts={pre}')
check('W4 exact budgets', budgets == (1620,6480), f'budgets={budgets}, floor={r}')
check('W4 mutation/legacy negative control', legacy == (1,96) and legacy != pre,
      f'legacy={legacy}')

# W5.
w5 = all(word_disk[n:n+2] == b'\x01\x00'
         for _,n in completed_troughs if n+2 <= H)
check('W5 trough reset depth', w5, f'troughs={len(completed_troughs)}')

# W6, independently accumulating runs in one pass per phase.
ones = [0]
for bit in word_disk:
    ones.append(ones[-1] + bit)
RUNGS = [(1,1),(3,2),(19,12),(84,53)]
w6_rows = {}
for h,q in RUNGS:
    assert gcd(h,q) == 1
    conductor = 3**q - 2**h
    base = bytes(((2*q*(n+1)-1)//(2*h))-((2*q*n-1)//(2*h)) for n in range(h))
    cmax = 0
    for shift in range(h):
        rot = base[shift:]+base[:shift]
        pos = [j for j,b in enumerate(rot) if b]
        carry = sum(3**(q-1-i)*2**j for i,j in enumerate(pos))
        cmax = max(cmax, carry)
    fires = []
    maximal_runs = 0
    for phase in range(h):
        start = None
        for n in range(H+1):
            aligned = n < H and word_disk[n] == base[(phase+n)%h]
            if aligned and start is None:
                start = n
            if not aligned and start is not None:
                length = n-start
                maximal_runs += 1
                if length >= 5:
                    lhs = 2**(length+start)
                    rhs = conductor*3**ones[start]*XR + cmax*2**start
                    if lhs > rhs:
                        fires.append((phase,start,length))
                start = None
    w6_rows[f'{h},{q}'] = {'maximal_runs': maximal_runs, 'fires': fires[:10]}
    check(f'W6 rung ({h},{q})', not fires,
          f'maximal_runs={maximal_runs}, fires={len(fires)}')

all_ok = all(checks.values())
result = {
    'arithmetic_model': 'exact Python integers and Fraction thresholds',
    'checks': checks,
    'schedule_sha256_prefix': word_hash[:8],
    'digest_note': 'schedule_sha256_prefix is the first eight hex characters of the SHA-256 of the computed 200,000-symbol schedule word, which equals the tracked e4_res_composition/assets/schedule.bin',
    'completed_cycles': len(completed_troughs),
    'windows_checked': windows,
    'repaired_counts': list(pre),
    'legacy_counts_negative_control': list(legacy),
    'budgets': list(budgets),
    'w6': w6_rows,
    'scope': 'word-level countermodel only; no fixed realizer; (RES) not settled',
}
(HERE/'audit.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('AUDIT PASS' if all_ok else 'AUDIT FAIL')
raise SystemExit(0 if all_ok else 1)
