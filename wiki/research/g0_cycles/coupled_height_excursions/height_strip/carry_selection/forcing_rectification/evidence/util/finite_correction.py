"""Finite signed correction rows, including their upper carry boundary.

The construction either returns verified simultaneous targets or reports that
its explicitly bounded class is empty. It does not assert that every unit
source supplies a member of that class.
"""

from fractions import Fraction as F
from .joint_sources import need, profile, primitive, val
INTERIOR_WORD = (1, 1, 1, 1, 1, 5, 1, 1, 1, 3, 1, 1, 2, 4)


def finite_columns(R, Z, q, d):
    """Check R+2R+d*2^q, with a final zero column and zero carry."""
    width = max(R.bit_length()+1, d.bit_length()+q, Z.bit_length()) + 1
    carry, carries = 0, [0]
    for k in range(width):
        b = (R >> k) & 1
        previous = (R >> (k-1)) & 1 if k else 0
        injection = (d >> (k-q)) & 1 if k >= q else 0
        total = b + previous + injection + carry
        need(total % 2 == (Z >> k) & 1, 'complete ordinary full-adder column')
        carry = total // 2
        carries.append(carry)
    need(carry == 0 and R >> width == Z >> width == 0,
         'finite upper boundary, including the carry')
    if d == 1:
        need(max(carries) <= 1, 'literal unit carry alphabet')
    return dict(width=width, carries=carries)


def construction(w, d):
    p = profile(w, d)
    t, a, D = p['t'], p['a'], p['D']
    need(primitive(w) == 2*t and t % 2 and a < 2*t, 'primitive scoped dimensions')
    need(len(set(p['H'][:t])) > 1, 'changing absolute height')
    need(all(x.denominator == 1 for x in p['x']), 'ordinary full source is required')
    P, Q = [int(z) for z in p['P']], [int(z) for z in p['Q']]
    S, U = [int(z) for z in p['S']], [int(z) for z in p['U']]
    al, H, ell, c = p['alpha'][:t], p['H'][:t], p['ell'][:t], p['c']
    source_columns = []
    for i in range(t):
        source_columns.append(dict(
            P=finite_columns(P[i], P[i+1] << al[i], val(P[i]), d),
            Q=finite_columns(Q[i], Q[i+1] << al[i], val(Q[i]), d)))

    targets, all_closed = [], 0
    rejection_counts = dict(edge_not_integer=0, outside_upper_boundary=0, seam=0)
    # Enumerating k=Q_0-R_0 is equivalent to these consecutive R_0 values.
    # Every possible target in 0<R_i<S_i is covered. No word or height cutoff.
    for R0 in range(1, S[0]):
        R, qs = [R0], []
        rejected = False
        for i in range(t):
            q = val(R[-1])
            need(q <= (S[i]-1).bit_length()-1, 'finite height bound at each row')
            n = 3*R[-1] + (d << q)
            if n % (1 << al[i]):
                rejection_counts['edge_not_integer'] += 1
                rejected = True
                break
            nxt = n >> al[i]
            if not 0 < nxt < S[(i+1) % t]:
                rejection_counts['outside_upper_boundary'] += 1
                rejected = True
                break
            R.append(nxt)
            qs.append(q)
        if rejected:
            continue
        if R[-1] != R0:
            rejection_counts['seam'] += 1
            continue
        all_closed += 1
        if min(qs) != 0:
            continue  # The divided row is also in the box and is checked.
        E = [R[i]-P[i] for i in range(t+1)]
        k = Q[0]-R0
        need(1-P[0] <= k <= Q[0]-1 and k != 0, 'nonzero controlled quotient')
        need(E[-1] == E[0]+U[0], 'twisted correction seam')
        columns = []
        for i in range(t):
            need(1-P[i] <= E[i] <= Q[i]-1, 'finite signed correction range')
            need((E[i+1] << al[i]) == 3*E[i] + d*((1 << qs[i])-(1 << ell[i])),
                 'signed ordinary source-conditioned correction edge')
            columns.append(finite_columns(R[i], R[i+1] << al[i], qs[i], d))
        N = sum(c[i] * (1 << qs[i]) for i in range(t))
        I = D*Q[0]-d*N
        need(d*N % D == 0 and d*N//D == R0, 'full D predicate, not a reduced modulus')
        need(I == D*k and I != 0, 'nonzero exact integer charge')
        need(D*E[0] == d*sum(c[i]*((1 << qs[i])-(1 << ell[i])) for i in range(t))
             -(1 << a)*U[0], 'full source charge including U')
        v = [al[i]+qs[(i+1) % t]-qs[i] for i in range(t)]
        ys = [R[i] >> qs[i] for i in range(t)]
        need(min(v) >= 1 and sum(v) == a and min(ys) > 0, 'positive target word')
        for i in range(t):
            need(3*ys[i]+d == ys[(i+1) % t] << v[i], 'literal target adjacency')
            need(val(3*ys[i]+d) == v[i], 'exact target exponent')
        per = primitive(v)
        need(per <= t < 2*t and sum(v[:per]) <= a < 2*a, 'both original ranks decrease')
        need(not set(ys) & set(int(x) for x in p['x']), 'target is unanchored at every source odd value')
        boundary = all(qs[i] in {0, H[i]} for i in range(t))
        phi = None
        if boundary:
            uhat = [F(1 << p['A'][i], 3**i)*U[i] for i in range(t+1)]
            flags = []
            for i in range(t):
                sigma = -1 if qs[i] else 1
                s = 1 if p['h'][i] >= 0 else -1
                flags.append(sigma*s == -1)
            phi, i = F(U[0]), 0
            while i < t:
                if not flags[i]:
                    i += 1
                    continue
                start = i
                while i < t and flags[i]:
                    i += 1
                phi += uhat[i]-uhat[start]
            need(3**t*phi == I and phi != 0, 'all switch endpoints and nonzero Phi')
        targets.append(dict(R=R[:-1], q=qs, v=v, odd_values=ys, E=E, k=k,
                            I=I, boundary=boundary, Phi=str(phi) if phi is not None else None,
                            primitive_odd_period=per, primitive_shortcut_period=sum(v[:per]),
                            target_columns=columns,
                            score=[max(abs(z) for z in E[:-1]), sum(abs(z) for z in E[:-1]), R0]))
    # The existence scan is finite; selection depends on the actual source P,
    # hence on both S and U. This dependence does not prove nonemptiness.
    boundary_targets = [z for z in targets if z['boundary']]
    chosen_pool = boundary_targets or targets
    chosen = min(chosen_pool, key=lambda z: z['score']) if chosen_pool else None
    return dict(d=d, word=w, t=t, a=a, D=D, P=P[:t], Q=Q[:t], S=S[:t], U=U[:t],
                quotient_range=[1-P[0], Q[0]-1], initial_states=S[0]-1,
                rejected=rejection_counts, all_closed=all_closed,
                canonical_targets=len(targets), boundary_targets=len(boundary_targets),
                source_columns=source_columns, targets=targets, chosen=chosen)


def check_finite_correction(inputs):
    for R in range(1, 257):
        finite_columns(R, 3*R+(R & -R), val(R), 1)
    for rec in inputs['controls']:
        unit = profile(rec['word'])
        need(all(z.denominator == 1 for z in unit['S'])
             and any(z.denominator != 1 for z in unit['U']),
             'ordinary-S controls lack a joint ordinary unit input')
    for rec in inputs['mirror_controls']:
        unit = profile(rec['word'])
        need(all(z.denominator == 1 for z in unit['U'])
             and any(z.denominator != 1 for z in unit['S']),
             'ordinary-U controls lack a joint ordinary unit input')
    cases = [(z['word'], z['forcing']) for z in inputs['controls'] + inputs['mirror_controls']]
    cases += [(INTERIOR_WORD, 5063), (inputs['switch_word'], 2617)]
    expected = {59: (1238, 0, 0, 0), 2741: (24668, 0, 0, 0),
                149: (5512, 0, 0, 0), 49: (2400, 0, 0, 0), 151: (1056, 0, 0, 0),
                125: (109472, 0, 0, 0), 251: (101776, 0, 0, 0),
                5063: (26290, 7, 7, 0), 2617: (68478, 393, 337, 1)}
    for word, d in cases:
        rec = construction(word, d)
        counts = tuple(rec[key] for key in ('initial_states', 'all_closed',
                                            'canonical_targets', 'boundary_targets'))
        need(counts == expected[d], 'complete bounded correction census')
        if d == 5063:
            chosen = rec['chosen']
            need(chosen['q'] == [1,1,1,0,0,0,1] and chosen['k'] == 719
                 and chosen['I'] == 1372571 and chosen['R'][0] == 13298,
                 'canonical interior correction with a nonzero controlled quotient')
            need((rec['P'][3], rec['Q'][3], chosen['R'][3]) == (32737, 29666, 34465),
                 'the additional upper target bit is necessary')
        if d == 2617:
            chosen = rec['chosen']
            need(chosen['q'] == [0,0,0,0,0,0,0,1,0] and chosen['k'] == 10581
                 and chosen['I'] == 138452385 and chosen['Phi'] == '46150795/6561',
                 'the internal switch keeps both endpoints and a nonzero charge')
