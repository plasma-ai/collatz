"""The cofactor jump has a real original lift and no prior window payment."""
import json
from pathlib import Path
from util.steering_core import ti, retained_profile, step, ZERO, RETURN_WORD, word_map
from util.steering_original_lift import original_class, N0, DN
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
K = 128
aa, cc, hh = word_map(map(int, RETURN_WORD))
constant = cc - 10 * aa + 50425 * hh
if not (constant % 9 == 0 and constant % 27 != 0):
    raise ArithmeticError('constant % 9 == 0 and constant % 27 != 0')
rr = (-50425 + 27 * (1 << K)) % (1 << K + 2)
mod = 1 << K + 2
st = retained_profile()
x = rr
shadow = -50425
odd = 0
for t in range(K + 1):
    p = x & 1
    if t < K:
        if not p == shadow & 1:
            raise ArithmeticError('p == shadow & 1')
        odd += p
    elif not (shadow == -10 and p == 1):
        raise ArithmeticError('shadow == -10 and p == 1')
    st = {d: step(s, p) for d, s in st.items()}
    if not ZERO not in st.values():
        raise ArithmeticError('ZERO not in st.values()')
    x = ti(x)
    shadow = ti(shadow)
if not (odd == 73 and x & 1):
    raise ArithmeticError('odd == 73 and x & 1')
cl = original_class(rr, K + 2)
if not N0 + DN * cl['j'] > 70 * (639 + K + 3):
    raise ArithmeticError("N0 + DN * cl['j'] > 70 * (639 + K + 3)")
out = dict(K=K, ternary_valuation=odd + 2, X_residue=rr, X_modulus=mod, no_complete_window_merger_through=639 + K + 1, odd_endpoint=True, original_guard=cl)
print('cofactor jump occurs on an original guard with odd endpoint and no window merger through768', flush=True)
(HERE / 'cofactor_original.json').write_text(json.dumps(out, indent=2) + '\n')
