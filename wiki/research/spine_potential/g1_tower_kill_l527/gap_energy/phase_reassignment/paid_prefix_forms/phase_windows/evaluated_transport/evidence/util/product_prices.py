"""First tests of the height ceiling and tau algebra; full primitive prices."""
from pathlib import Path
from fractions import Fraction as F
import json
import math
import sys

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0, str(HERE))
import word_forms
import stair_products


def tau(a, t, inverse=False):
    return [x * t ** ((1 if inverse else -1) * (j // 2)) for j, x in enumerate(a)]


def main():
    t = F(2, 3)
    # tau fixes a linear polynomial but does not pass it through a product.
    linear = [F(1), F(-1)]
    need((tau(stair_products.mul(linear, linear), t) != stair_products.mul(linear, tau(linear, t))), 'check: tau(stair_products.mul(linear, linear), t) != stair_products.mul(linear, tau(linear, t))')
    out = []
    for mode in ('lin_even', 'lin_odd', 'even'):
        for r in (4, 8, 12, 16, 24, 32, 48, 64):
            m = (5 * r) // 2
            Q = stair_products.explicit_Q(m, r, mode)
            result = word_forms.price('stair', m, r, Q)
            a, b = int(result['A']), int(result['B'])
            g = int(result['common'])
            d = int(result['denominator'])
            rec = dict(mode=mode, r=r, m=m, degree=len(Q)-1,
                       V=result['V'], logM=math.log2(max(abs(a), abs(b))),
                       gain=result['paid_gain'], denominator_bits=math.log2(d),
                       gcd_bits=math.log2(g), gcd_v2=word_forms.pc.v2(g),
                       Q_positive=word_forms.pc.ev(Q, 2*t**16)>0,
                       P_positive=b>0,
                       endpoint_v2=result['endpoint_v2'], residual_v2=result['residual_v2'])
            out.append(rec)
            print(json.dumps(rec), flush=True)
            (OUTPUT / 'product_prices.json').write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    main()
