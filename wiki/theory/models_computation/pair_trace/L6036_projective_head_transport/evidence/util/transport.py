"""Exact full-path transport tests and a finite replay of the proved unit ray."""
from fractions import Fraction as F
import json
from pathlib import Path

from .arithmetic import affine, inverse_profile, trace

PAIR_TRACE = Path(__file__).resolve().parents[3]


def require(test, message):
    if not test:
        raise AssertionError(message)


def compact(q):
    if isinstance(q, int):
        q = F(q)
    if max(q.numerator.bit_length(), q.denominator.bit_length()) < 160:
        return str(q)
    return dict(numerator_bits=q.numerator.bit_length(),
                denominator_bits=q.denominator.bit_length(),
                positive=q > 0)


def check_case(n, t, m, M, extra, a=3, label=''):
    q = F(1, a-2)
    xs, As, ow = trace(n, t+extra, a)
    dx, dk, dw = trace(m, M, a)
    require(dx[-1] == xs[t], 'incoming endpoint')
    R = (F(xs[-1])+q)/As[-1]
    old = inverse_profile(xs[t], dw, R*As[t]-xs[t], a=a)
    new = inverse_profile(xs[-1], dw+ow[t:], q, a=a)
    gain = dk[-1]/As[t]
    old_rho, new_rho, old_psi, new_psi = [], [], [], []
    for prof, At, rhos, psis in ((old, As[t], old_rho, old_psi),
                               (new, As[-1], new_rho, new_psi)):
        last_rho = F(-1)
        last_psi = F(-1)
        for j, (z, k, Y) in enumerate(prof):
            gamma = k/At
            rho, psi = Y/z, (Y-q)/(F(z)+q)
            p = gamma*(F(z)+q)
            require(Y >= q and rho >= last_rho and psi >= last_psi,
                    'projective coordinates monotone backwards')
            require(psi == R/p-1, 'shifted projective price')
            require(Y == R/gamma-z, 'stationary completion anchor')
            if j:
                zz, kk, YY = prof[j-1]
                gg, pp = kk/At, (kk/At)*(F(zz)+q)
                if z == 2*zz:
                    require((gamma,p) == (gg/2, pp-q*gg/2), 'even price')
                    require(rho == YY/zz, 'even relative anchor')
                else:
                    require((gamma,p) == (a*gg/2, pp), 'odd price')
                    require(rho-YY/zz == (F(zz)+YY)/(zz*(2*zz-1)),
                            'odd relative anchor')
            rhos.append(rho); psis.append(psi)
            last_rho, last_psi = rho, psi
        require(max(rhos) == rhos[-1] and max(psis) == psis[-1],
                'terminal cost equals full-path cost')
    require(new_rho[extra:] == old_rho and new_psi[extra:] == old_psi,
            'inherited projective coordinates stationary')
    require(max(new_rho) == max(old_rho) and max(new_psi) == max(old_psi),
            'no added original-tail projective cost')
    if gain > 1:
        require(F(m)+q < (F(xs[t])+q)/As[t] <= R, 'sharpened source bound')
        require(max(new_psi) < R/(1+q)-1, 'all-gaining-head shifted cone')
        require(max(new_rho) < R-1, 'all-gaining-head ordinary cone')
    # Unlike absolute Y, changing R is uniformly Lipschitz on a fixed cone.
    Delta = F(7, 11)
    C = max(new_psi)
    for z,k,Y in new:
        gamma = k/As[-1]
        psi = (Y-q)/(F(z)+q)
        moved = (Y+Delta/gamma-q)/(F(z)+q)
        require(moved-psi == Delta*(1+psi)/R, 'horizon change identity')
        require(moved-psi <= Delta*(1+C)/R, 'uniform horizon change')
    p,c,d = affine(dw+ow[t:], a)
    require(d*xs[-1]-c == p*m, 'whole incoming conductor')
    return dict(label=label, multiplier=a, source_bits=n.bit_length(),
                time=t, extra=extra, donor_bits=m.bit_length(),
                incoming_length=M, relative_clock=compact(gain),
                root_completion=compact(R),
                rho_cost=compact(max(old_rho)), psi_cost=compact(max(old_psi)),
                absolute_old_cost=compact(max(row[2] for row in old)),
                absolute_new_cost=compact(max(row[2] for row in new)))


def unit_escape(blocks=80):
    """A legal expanding unit ray in a small projective cone at endpoint 7.

    At unit z, one of three same-parity exponents in [5,10] gives a unit
    predecessor. Choose the first. Q>=32; gamma shrinks by <=3/32 per
    block; gamma*z loses gamma_old/Q. These facts prove the infinite ray.
    """
    z, gamma, R = 7, F(1), F(8)
    y = R/gamma-z
    first_exponents = []
    M = P = 0
    carry = 0
    # The chronological head prepends one odd and e-1 even letters each block.
    word = ''
    for j in range(blocks):
        require(z % 3 != 0 and z & 1, 'unit odd branch state')
        choices = (6,8,10) if z % 3 == 1 else (5,7,9)
        e = next(e for e in choices if (2**e*z-1)%9 in (3,6))
        Q = 2**e
        zz = (Q*z-1)//3
        gg = gamma*F(3,Q)
        require(zz > z and zz%3 and zz&1, 'strict expanding unit ray')
        require(gg*zz == gamma*z-gamma/Q, 'physical-price telescoping')
        require(gg <= F(3,32)**(j+1), 'geometric clock bound')
        require(gg*zz >= F(202,29), 'positive compactified boundary price')
        yy = R/gg-zz
        require(yy/zz <= F(15,101), 'small relative cone forever')
        require(gg*(zz+1)>2, 'inside every gaining-head price corridor')
        require(gg < 1, 'no ray node gains')
        if j < 12:
            first_exponents.append(e)
        word = '1'+'0'*(e-1)+word
        z,gamma,y = zz,gg,yy
    pp,cc,dd = affine(word)
    require(dd*7-cc == pp*z, 'full ray conductor')
    require(trace(z,len(word))[0][-1] == 7, 'literal ray endpoint')
    require(trace(z,len(word))[2] == word, 'literal ray word')
    prof = inverse_profile(7, word)
    require(all(Y/F(x) <= F(15,101) for x,k,Y in prof), 'all intermediate states')
    return dict(endpoint=7, blocks=blocks, first_exponents=first_exponents,
                length=len(word), odd_count=word.count('1'),
                last_source_bits=z.bit_length(), gamma=compact(gamma),
                relative_anchor=compact(y/z),
                guaranteed_rho_cap='15/101', boundary_physical_price_floor='202/29')


def run():
    rows = []
    for spec in [(27,1,27,1,2,'old absolute-cap counterexample'),
                 (27,3,27,3,5,'27 through 31 and 47'),
                 (27,27,27,27,2,'27 through 251'),
                 (27,59,15,1,3,'first new even-side head'),
                 (31,0,27,3,5,'unrestricted 31 distinction'),
                 (31,56,23,0,2,'first unit head for 31'),
                 (1567,7,703,74,4,'first deep odd-side head'),
                 (46,0,27,58,1,'large absolute boundary at 46')]:
        n,t,m,M,e,label=spec
        rows.append(check_case(n,t,m,M,e,label=label))
    fixture = json.loads((PAIR_TRACE / 'L6035_required_excursion_height/evidence/assets/guarded_sources.json').read_text())
    for kind in ('construction','prefix_lift'):
        row=fixture[kind]
        n,m,w=int(row['source']),int(row['donor']),row['word']
        rows.append(check_case(n,0,m,len(w),65 if kind=='prefix_lift' else 4,
                               label='L6035 '+kind))
    rows.append(check_case(7,10,7,10,5,a=5,label='five positive prefix'))
    rows.append(check_case(13,0,13,7,7,a=5,label='five positive cycle'))
    escape = unit_escape()
    # Direct sign check for the three-minus cycle: inverse odd decreases rho.
    minus = inverse_profile(7,'1',F(1),a=3,b=-1)
    require([F(Y,x) for x,k,Y in minus] == [F(1,7),F(1,15)],
            'minus sign-control failure')
    result=dict(cases=rows,unit_escape=escape,
                minus_odd_ratios=['1/7','1/15'])
    return result
