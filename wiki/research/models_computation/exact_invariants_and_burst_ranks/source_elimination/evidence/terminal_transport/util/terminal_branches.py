"""Exact first-hit terminal branches with the original rank and full v3 retained."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, v, require, rho, kappa
from terminal_transport import replay


def first_even_branch(e):
    require(e % 2 == 1, 'positive even-reserve plus entry')
    i = 2 + v(e, 3)
    z = 2**e
    U = 3*(z+1)
    require(v(U, 3) == i, 'complete entry valuation')
    R = 2**i*(U//3**i)
    x = U-1
    word = 'EO'*(e//2)+'E'
    y = replay(x, word)[-1]
    require(y == 3**((e+1)//2)+1, 'pure-even terminal identity')
    require(replay(z, 'E'*e)[-1] == 1, 'companion first hit')
    require(rho(y) < R, 'pure-even branch pays unchanged original')
    if e >= 5:
        require(y+1 < R, 'value suffices beyond the two small exceptions')
    return {'e': e, 'i': i, 'R_bits': R.bit_length(),
            'terminal_bits': y.bit_length(), 'paid': True}


def one_odd_family(i):
    # Smallest odd k giving exactly this ternary reserve. No huge path traversal.
    k = 2*3**(i-1)-1
    K = 2**k
    U = 2*K-1
    require(v(U, 3) == i, 'one-odd exact source valuation')
    w = U//3**i
    R = 2**i*w
    q = R//2
    z = U//3-1
    m = (2**(k-1)-1)//3
    require(z == 4*m and m > 1 and m % 2 == 1, 'one-odd native lower entry')
    require(T(m) == 2**(k-2), 'one-odd followed by exact even tail')
    require(T(U-1) == K-1, 'source initial E')
    for j in sorted(set((0, 1, k//2, k-1))):
        x = 3**j*2**(k-j)-1
        require(x % 2 == 1 and T(x) == 3**(j+1)*2**(k-j-1)-1,
                'compressed source odd burst')
        require(kappa(x+1) == K > R, 'source original-rank nonpayment')
    terminal = 3**k-1
    require(rho(terminal) == (3**k+1)//2 > K > R,
            'terminal ordinary rank exceeds original')
    r = 1
    while 2**(i+r) < 3**i:
        r += 1
    require(i+r <= k and 2**(i+r) > 3**i, 'price threshold with integer margin')
    Q = 2**(k-r)
    require(Q < q < R < K, 'strictly decreasing covered-switch price')
    require(2*Q >= q, 'minimal waiting gap')
    require(2*Q < R <= 4*Q, 'minimal direct-payment gap is one less')
    lower = 3**(k-r)-1
    require(terminal+1 == 3**r*(lower+1), 'new power companion relation')
    if i == 4:
        require(q < K//4 < R, 'quarter cannot reset at reserve four')
    if i == 6:
        require(K//4 > R, 'quarter cannot even pay at reserve six')
    s = r + r % 2
    sx = replay(terminal, 'EO')[-1]
    sy = replay(lower, 'EO' if r % 2 == 0 else 'EE')[-1]
    require(sx == 3**s*sy+(3**s-1)//4,
            'parity-aware variable-gap first transport')
    return {'i': i, 'k': k, 'R_bits': R.bit_length(), 'waiting_gap': r,
            'payment_gap': r-1, 'terminal_bits': terminal.bit_length(),
            'new_even_gap': s, 'quarter_below_R': K//4 < R,
            'quarter_below_old_q': K//4 < q}


def main():
    # The all-e proof uses this exact base and a ratio induction by e -> e+2.
    e = 27
    require(4*2**e > 3*e*(3**((e+1)//2)+2), 'all-odd-e analytic base')
    require(4*e > 3*(e+2), 'ratio induction closes for e>=27')
    pure = [first_even_branch(e) for e in list(range(1,28,2))+[81,243,729]]
    one = [one_odd_family(i) for i in range(2,11)]
    require(replay(10, 'EO')[-1] == 8, 'plus calibration')
    require(T(T(10,3,-1),3,-1) == 7 and T(T(4,3,-1),3,-1) == 1,
            'natural minus terminal control remains unpaid')
    for cyc in ([13,33,83,208,104,52,26],[17,43,108,54,27,68,34]):
        require(all(T(cyc[j],5,1)==cyc[(j+1)%len(cyc)] for j in range(len(cyc))),
                'five control cycle')
    (HERE/'terminal_branches.json').write_text(json.dumps({'pure_even': pure,
        'one_odd': one, 'standing': 'Exact symbolic branch proofs and finite calibrations; no whole supplier.'},indent=2)+'\n')
    print('Pure-even original branch: analytic tail plus',len(pure),'exact cases passed')
    print('One-odd reserve, exponent, minimal waiting gap:',[(r['i'],r['k'],r['waiting_gap']) for r in one])


if __name__ == '__main__':
    main()
