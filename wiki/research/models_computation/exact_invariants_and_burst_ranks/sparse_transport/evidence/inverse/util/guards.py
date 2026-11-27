"""Finite-budget progression search. Tail thresholds are explicit; unresolved finite exceptions are not negative certificates."""

from fractions import Fraction
from util.common import require, shortcut


def parse(j, v, root, excess, node_cap=2000000, initial_depth=0):
    H = 2**j*v-1
    a, b, M = root['a'], root['b'], root['n']
    h = a-j
    require(h >= 1 and 0 < v < 2**h and v % 6 in (1, 5), 'unit class')
    require(Fraction(root['c']).denominator == 2**h, 'root shadow')
    qmax = b+excess
    parameter_reserve = b+initial_depth
    gamma = Fraction(2*H-1, 3*H)
    ratio = max(Fraction(H, M), Fraction(2**a, 3**b))
    bound = ratio/gamma**qmax
    max_two = (bound.numerator-1)//bound.denominator
    beta = Fraction(2)**(b-a)*Fraction(2, 3)**excess
    denom = beta*(H+1)-1
    if denom > 0:
        bound = Fraction(H)/denom
        max_two = min(max_two, (bound.numerator-1)//bound.denominator)
    dmax = max_two.bit_length()-1
    p3 = [3**r for r in range(max(parameter_reserve, excess)+1)]
    hs, vs = 2**a*3**initial_depth, 2**h*3**initial_depth
    pending = [(M, 3**parameter_reserve, 0, 0, 0, 0, ())]
    visited = 0
    certificates = []
    finite = []
    complete = True

    def certificate(nn, ns, q, d, e, s, blocks):
        hb, step = H+hs*s, hs*p3[e]
        diff = ns-step
        if diff < 0:
            tmin, tmax = max(0, (nn-hb)//(-diff)+1), None
        elif diff == 0 and nn < hb:
            tmin, tmax = 0, None
        elif diff > 0 and nn < hb:
            tmin, tmax = 0, (hb-nn-1)//diff
        else:
            return None
        inverse = ''.join('1'*r+('0' if ev else '') for r, ev in blocks)
        word = inverse[::-1]
        for t in (tmin, tmin+1, tmin+3):
            zz = s+p3[e]*t
            vv = v+vs*zz
            if vv % 3 == 0 or (tmax is not None and t > tmax):
                continue
            p = nn+ns*t
            require(0 < p < 2**j*vv-1, 'guarded smaller source')
            z = p
            for letter in word:
                require(z % 2 == int(letter), 'guarded literal word')
                z = shortcut(z)
            require(z == M+3**parameter_reserve*zz, 'guarded endpoint')
        return {'q': q, 'd': d, 'odd_excess': max(q-b, 0),
                'guard_depth': e, 's': s,
                'modulus': p3[e], 'tmin': tmin, 'tmax': tmax,
                'partner0': nn, 'partner_step': ns, 'word': word}

    while pending:
        n, ns, q, d, e, s, blocks = pending.pop()
        visited += 1
        if visited > node_cap:
            complete = False
            break
        remaining = qmax-q
        hb, step = H+hs*s, hs*p3[e]
        # All remaining O is a lower affine bound for every t>=0.
        if (2**remaining*ns >= 3**remaining*step and
                2**remaining*(n+1) >= 3**remaining*(hb+1)):
            continue
        nn, nstep, ee, ss = n, ns, e, s
        for r in range(remaining+1):
            qq = q+r
            hit = certificate(nn, nstep, qq, d, ee, ss,
                              blocks+((r, False),))
            if hit is not None:
                if hit['tmax'] is None:
                    certificates.append(hit)
                    # The recorded tail covers this whole subtree
                    # asymptotically; finite exceptions remain explicit.
                    break
                finite.append(hit)
            if d < dmax:
                pending.append((2*nn, 2*nstep, qq, d+1, ee, ss,
                                blocks+((r, True),)))
            if r == remaining:
                break
            if qq < parameter_reserve:
                if nn % 3 != 2:
                    break
                require(nstep % 3 == 0, 'reserved odd guard')
                nn, nstep = (2*nn-1)//3, 2*nstep//3
            else:
                # Refine t=l+3*t_new; retain the unique integral digit.
                digit = ((1-2*nn)*pow(2*nstep, -1, 3)) % 3
                nn = (2*(nn+nstep*digit)-1)//3
                nstep *= 2
                ss += p3[ee]*digit
                ee += 1
                require(ee == qq+1-parameter_reserve and ss < p3[ee],
                        'exact guard')
                if (v+vs*ss) % 3 == 0:
                    break
            require(nn > 0, 'positive representative')
    modulus = 3**max(excess-initial_depth, 0)
    minimal_guards = []
    for c in sorted(certificates, key=lambda c: (c['modulus'], c['s'])):
        if not any(c['s'] % m == s for s, m in minimal_guards):
            minimal_guards.append((c['s'], c['modulus']))
    unit_residues = modulus if initial_depth else (
        2*modulus//3 if modulus > 1 else 1)
    covered = sum(modulus//m if initial_depth or m > 1 else unit_residues
                  for _, m in minimal_guards)
    coverage = []
    for residue in range(modulus if modulus <= 6561 else 0):
        if (v+vs*residue) % 3 == 0:
            continue
        hits = [c for c in certificates if residue % c['modulus'] == c['s']]
        threshold = min((c['s']+c['modulus']*c['tmin'] for c in hits),
                        default=None)
        coverage.append({'residue': residue, 'threshold': threshold})
    return {'complete': complete, 'visited': visited, 'dmax': dmax,
            'pending': len(pending), 'certificates': certificates,
            'finite_certificates': finite, 'coverage_modulus': modulus,
            'coverage': coverage,
            'minimal_guards': minimal_guards, 'covered': covered,
            'unit_residues': unit_residues,
            'actual_covered': any(c['s'] == 0 and c['tmin'] == 0
                                  for c in certificates)}
