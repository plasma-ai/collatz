"""First-passage cuts, original-normalized charges, and guard scope.

Every finite F test uses one unchanged paid positive original.  No infinite
ordinary realization, divergent source, or minimum is inferred from a word.
"""

from fractions import Fraction as F

from .core import I, P, C6, w, original, trace, price, require, full_depth
from .size_charge import binary_size, reset

AF = F(43, 6912)
HEAD = P + w(8)*2 + w(16) + w(32)
M_BOUNDARY = 4*C6+3
M_ALL = 3+4*M_BOUNDARY


def products(word):
    gains, total = [F(1)], F(0)
    for bit in word:
        total += 1/gains[-1]
        gains.append(gains[-1]*F(3 if bit == '1' else 1, 2))
    return gains, total


def input_constants():
    require(M_BOUNDARY == F(5378787, 7153), 'boundary all-step sum')
    require(M_ALL == F(21536607, 7153), 'arbitrary-phase all-step sum')
    for r in (6, 7, 8, 16, 32, 64, 128):
        gains, total = products(w(r))
        v = F(8, 9)**r
        require(total == 19-18*v and gains[-1] == 1/(2*v), 'exact block sum')
        require(total+M_BOUNDARY/gains[-1] <= M_BOUNDARY, 'boundary tail majorant')
        remaining = M_BOUNDARY
        for t in range(len(w(r))-1, -1, -1):
            # R(t)=1+R(t+1)/multiplier(t).
            remaining = 1+remaining*F(2, 3 if w(r)[t] == '1' else 1)
            require(remaining <= M_ALL, 'every internal starting phase')
        require(remaining <= M_BOUNDARY, 'full block consistency')
    require((1 << 18)-4 > 2*M_ALL, 'all actual guarded input sizes exceed twice majorant')
    print('Exact input majorants: boundary', M_BOUNDARY, 'all phases', M_ALL)


def first_passages(path, label):
    future = ''.join(w(r) for r in path)
    n = original(HEAD+future+I*6)
    m = F(129*n-239, 256)
    require(m.denominator == 1 and price(int(m)) < price(n), 'same originally paid source')
    x = trace(n, len(HEAD))[0][-1]
    y = trace(int(m), len(HEAD))[0][-1]
    xs, px, ex, iw = trace(x, len(future))
    ys, py, ey, ow = trace(y, len(future))
    require(iw == future, 'complete literal input')
    require(y+1 == AF*(x+1)+F(569, 576), 'literal reached F comparison')
    prev, aj, count = 0, AF, 0
    max_gap, max_odd, peak_A, peak_ratio = 0, 0, F(0), F(0)
    records = [0]
    run = 0
    # Centred and shifted completions differ; preserve both explicitly.
    for t in range(1, len(future)+1):
        run = run+1 if ow[t-1] == '1' else 0
        max_odd = max(max_odd, run)
        at = AF*py[t]/px[t]
        if at >= aj:
            continue
        H, G = px[t]/px[prev], py[t]/py[prev]
        Z, Zn = xs[prev]+1, xs[t]+1
        A = (ey[t]-ey[prev])*py[prev]
        input_even = (ex[t]-ex[prev])*px[prev]
        all_input = sum((px[prev]/px[s] for s in range(prev, t)), F(0))
        require(at == aj/3 and iw[t-1] == '1' and ow[t-1] == '0', 'unit first-passage drop')
        require(all(AF*py[s]/px[s] >= aj for s in range(prev, t)), 'entire pre-stop comparison')
        require(all(px[s]/px[prev] >= F(1, 4) for s in range(prev, t+1)), 'input interval floor')
        require(A <= all_input <= M_ALL, 'uniform group deposit bound')
        require(G == H/3 and G >= F(1, 12), 'whole group gain floor')
        cap = aj*aj*Z
        margin = cap-at*at*Zn/G
        require(margin == aj*aj*(F(2, 3)*Z-input_even/3), 'all-clock margin identity')
        require(margin >= cap/2, 'all-clock half-capital bound')
        Kx = F(xs[prev]+5)/px[prev]
        source_increment = ey[t]-ey[prev]
        centre_cap = aj*aj*(xs[prev]+5)
        require(centre_cap/py[prev] == AF*aj*Kx, 'original normalization of old capital')
        require(A/centre_cap == source_increment/(AF*aj*Kx), 'old unpaid rate exactly identified')
        # The full intercept identity must use X=x+5 and the entire group.
        q = ys[prev]-aj*(xs[prev]+5)
        qn = ys[t]-at*(xs[t]+5)
        B_over_H = F(xs[t]+5)/H-(xs[prev]+5)
        require(A == (qn+1)/G-(q+1)+aj*B_over_H, 'actual signed intercept charge')
        peak_A = max(peak_A, A)
        peak_ratio = max(peak_ratio, A/cap)
        max_gap = max(max_gap, t-prev)
        prev, aj = t, at
        records.append(t)
        count += 1
    print(label, 'bits', n.bit_length(), 'first passages', count,
          'max gap', max_gap, 'observed max odd run', max_odd,
          'peak group A', binary_size(peak_A), 'peak A/capital', binary_size(peak_ratio),
          'uncompleted suffix', len(future)-prev)
    return records, iw, ow


def long_first_block():
    # A coarse W-boundary group becomes arbitrarily long while the rational
    # middle of its actual output is the short 1,2 cycle.  The final nine
    # positions are retained, rather than dropped from the depth check.
    for r in (6, 12, 24, 48, 96, 192):
        records, _, word = first_passages([r, 6], 'long first block '+str(r))
        dn, qn, actual = reset(-3, F(-1, 27), r)
        require(word.startswith(actual), 'unchanged-source output agrees with guarded reset')
        middle = actual[:3*r-8]
        require(middle[:6] == '100101', 'complete preperiod')
        require(all(b == ('1' if j % 2 == 0 else '0') for j, b in enumerate(middle[6:])), 'long middle alternates')
        require(max(len(run) for run in actual.split('0')) <= 10, 'first block odd-run bound including tail')
        require(dn < -3, 'whole first block is a coarse record group')
        # The record envelope at block boundaries is at least three times this length,
        # although this does not establish or refute an infinite H2 conclusion.
        print('  coarse first group length', 3*r+1, 'coarse envelope lower bound', 3*(3*r+1),
              'output first block odd runs at most 10')


def arbitrary_h2_scope():
    # Stay above the original J through a growing I run and a long even gap.
    # This defeats a CONSTANT local input reciprocal bound from H2 plus a
    # finite forward J-floor.  It does not refute a size-dependent bound.
    for k in (4, 12, 24, 48):
        r = 8*k
        prefix = I*r + '0'*k + I*6
        n = original(prefix)
        values, _, _, word = trace(n, len(prefix))
        require(word == prefix and full_depth(n) == 6, 'whole finite original is pd with full D=6')
        require(all(price(z) >= price(n) for z in values), 'entire tested forward J-floor')
        cut = 3*r
        _, gains, even, continuation = trace(values[cut], k)
        require(continuation == '0'*k, 'literal long even gap')
        require(even[-1] == (1 << k)-1, 'unbounded local even deposit')
        print('Arbitrary-H2 guard test:', 'even gap', k, 'input bits', n.bit_length(),
              'full D=6, finite J-floor, local deposit', even[-1])


def beyond_sparse_gaps():
    # The following first-passage estimate uses only a proved reciprocal
    # bound on the actual input segment.  There is no W-language assumption.
    for k in (4, 12, 24, 48):
        future = I*(8*k)+'0'*k+I*12
        n = original(HEAD+future)
        m = F(129*n-239, 256)
        require(m.denominator == 1 and price(int(m)) < price(n), 'unchanged paid original beyond W')
        x = trace(n, len(HEAD))[0][-1]
        y = trace(int(m), len(HEAD))[0][-1]
        xs, px, ex, iw = trace(x, len(future))
        ys, py, ey, ow = trace(int(y), len(future))
        require(iw == future and len(set(xs)) == len(xs), 'actual distinct input prefix outside W')
        R = F(len(future), min(z+1 for z in xs))
        require(R <= F(1, 3), 'rigorous reciprocal majorant for entire tested prefix')
        prev, aj, count, peak = 0, AF, 0, F(0)
        for t in range(1, len(future)+1):
            at = AF*py[t]/px[t]
            if at >= aj:
                continue
            Z, Zn = xs[prev]+1, xs[t]+1
            G = py[t]/py[prev]
            A = (ey[t]-ey[prev])*py[prev]
            E = (ex[t]-ex[prev])*px[prev]
            total = sum((px[prev]/px[s] for s in range(prev, t)), F(0))
            require(at == aj/3, 'all-step first-passage defect')
            require(A <= total <= Z*R/(1-R), 'original-scale reciprocal charge')
            require(E <= F(Z, 2), 'input deposit is at most half current shifted size')
            cap = aj*aj*Z
            require(cap-at*at*Zn/G >= cap/2, 'half-capital margin without sparse-gap language')
            peak = max(peak, A)
            prev, aj = t, at
            count += 1
        print('Beyond W: long even gap', k, 'groups', count, 'max deposit', binary_size(peak),
              'unfinished final clocks', len(future)-prev, 'general reciprocal bound passes')


def main():
    input_constants()
    for path in ([12, 8]*12, [6, 20, 7]*12, [6, 7, 8, 12, 20, 32]*8):
        first_passages(path, 'mixed original')
    long_first_block()
    arbitrary_h2_scope()
    beyond_sparse_gaps()
    print('PASS: first-passage identities and scoped first tests; no infinite supplier asserted.')
