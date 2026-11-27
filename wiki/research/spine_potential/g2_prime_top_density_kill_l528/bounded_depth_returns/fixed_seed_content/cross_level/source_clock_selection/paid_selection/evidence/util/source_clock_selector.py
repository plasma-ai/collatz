"""The same priced congruence selector at actual clocks of one binary source."""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs
from joint_selector import construct

def main():
    z = 695043993217074413482397858526745180
    out = []
    for T in (91, 98, 105, 112, 119, 126):
        pref = pairs(z, T + 30)
        word = ''.join(('0' if r[2] % 2 else '1' for r in pref[T:T + 14]))
        need(word[:7] in ('1101110', '1110110'), "word[:7] in ('1101110', '1110110')")
        need(word[7:] in ('1101110', '1110110'), "word[7:] in ('1101110', '1110110')")
        g0 = gcd(*(pref[T + t + 4][0] for t in range(12)))
        r = construct(z, T, 11, T + 15, True, g0)
        r.update(y=pref[T][2], word=word, prefix=pref[T][:2], final_clock=T + 15)
        out.append(r)
    (HERE / 'source_clock_selector.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS six actual original clocks, exact precision at the charged final clock, and the same source; finite rates only')
if __name__ == '__main__':
    main()
