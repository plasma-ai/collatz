"""Recompute literal-path witnesses without the corpus cylinder implementation.

All inequalities are rational and every mathematical guard remains live -O.
This is an independent calculation by the same author, not a tier audit.
"""
from fractions import Fraction as Q
from math import gcd



def need(condition, label):
    if not condition:
        raise ValueError(label)


def log2_floor(x):
    need(x > 0, 'positive logarithm argument')
    j = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** j:
        j -= 1
    need(Q(2) ** j <= x < Q(2) ** (j + 1), 'exact power bracket')
    return j


def paths(w, N, m, seed):
    fw, fs = [seed], [Q(1)]
    bw, bs = [seed], [Q(1)]
    for e in w[:N]:
        value, remainder = divmod(m * fw[-1] + 1, 1 << e)
        need(remainder == 0 and value % 2, 'literal forward path')
        fw.append(value)
        fs.append(fs[-1] * Q(m, 1 << e))
    for e in w[N:][::-1]:
        value, remainder = divmod((bw[-1] << e) - 1, m)
        need(remainder == 0 and value > 0 and value % 2, 'literal inverse path')
        bw.append(value)
        bs.append(bs[-1] * Q(1 << e, m))
    return fw, fs, bw, bs


def chamber(points):
    pts = sorted(points, key=lambda x: x[2])
    need(len(set(x[2] for x in pts)) == len(pts), 'distinct actual targets')
    lower, upper = None, None
    lower_pairs, upper_pairs = [], []
    for a, b in zip(pts, pts[1:]):
        slope_difference = b[3] - a[3]
        if slope_difference == 0:
            continue
        root = Q(a[2] - b[2]) / slope_difference
        need(root != 0, 'nonzero collision displacement')
        if root < 0:
            if lower is None or root > lower:
                lower, lower_pairs = root, []
            if root == lower:
                lower_pairs.append([a[:2], b[:2]])
        else:
            if upper is None or root < upper:
                upper, upper_pairs = root, []
            if root == upper:
                upper_pairs.append([a[:2], b[:2]])
    return lower, upper, lower_pairs, upper_pairs


def verify(rec):
    w, chosen = rec['word'], rec['assignment']
    m, seed, N, L = rec['multiplier'], rec['seed'], rec['N'], rec['L']
    K, E = len(w), sum(w)
    need((K, E) == (1239, 2877) and m == 5 and seed == 7, 'fixture domain')
    D = (1 << E) - m ** K
    need(D > 0 and gcd(D, 2*m) == 1, 'positive invertible denominator')
    a, b, S = 1, 0, 0
    affine = []
    for e in w:
        affine.append((Q(a, 1 << S), Q(b, 1 << S)))
        b = m*b + (1 << S)
        a *= m
        S += e
    numerator = first = b
    nums = []
    for e in w:
        nums.append(numerator)
        numerator, remainder = divmod(m*numerator + D, 1 << e)
        need(remainder == 0 and numerator % 2, 'rational odd rows')
    need(numerator == first and len(set(nums)) == K, 'simple rational closure')
    need(min(nums) > D, 'all values exceed one')
    q = D // gcd(D, first)
    need(q > 1, 'noninteger rational source')
    rho, y0 = Q(m**K, 1 << E), Q(first, D)
    H = Q(K, m) / (1-rho)
    B = 2
    while 1 << (B-2) < H:
        B += 1
    t = B-1
    need(B == rec['B'] and min(N, L) >= t, 'height and window fit')
    need(all(u > 1 for u, beta in affine[1:]), 'unique homogeneous record zero')

    fw, fs, bw, bs = paths(w, N, m, seed)
    points = [('F', i, p, fs[i]) for i, p in enumerate(fw)]
    points += [('B', j, bw[j], bs[j]) for j in range(1, L+1)]
    lower, upper, lower_pairs, upper_pairs = chamber(points)
    d = y0-seed
    need(d == Q(fw[-1]-bw[-1])/(bs[-1]-fs[-1]), 'literal seam collision')
    pairs = lower_pairs if d == lower else upper_pairs if d == upper else []
    need(len(pairs) == 1 and set(pairs[0]) == {('F', N), ('B', L)},
         'unique terminal first collision')
    need(-1 < d < 0, 'unit nonintegrality certificate')
    target = fw[:N] + bw[:0:-1]
    order = sorted(range(K), key=nums.__getitem__)
    need(all(target[j] > target[i] for i, j in zip(order, order[1:])),
         'integer target follows rational rank')
    free = set(range(N-t+1, N+t))
    radius, margins, moduli, defects = [], [], [], []
    intervals = []
    for i, (u, beta) in enumerate(affine):
        F = sum(w[(i+j) % K] for j in range(t))
        M = (1 << (F+1)) * m**t
        r = nums[i] * pow(D, -1, M) % M
        low, high = u+beta, u*H+beta
        intervals.append((low, high))
        R = M//2 if i in free else 0
        radius.append(R)
        moduli.append(M)
        if i in free:
            need(target[i]-low >= R and high-target[i] > R, 'rounding interval')
            margins.append(min(Q(target[i])-low, high-target[i])/R)
            delta = (r-target[i]) % M
            if delta > R:
                delta -= M
            need(chosen[i] == target[i]+delta, 'deterministic nearest rounding')
        else:
            need(chosen[i] == target[i], 'literal anchor fixed')
        need(low <= chosen[i] < high, 'chosen transport interval')
        need(chosen[i] % 2 and (chosen[i]*D-nums[i]) % M == 0,
             'chosen joint residue')
        defect = (1 << w[i])*chosen[(i+1) % K]-m*chosen[i]-1
        need(defect % M == 0, 'row defect divisible by joint modulus')
        defects.append(defect)
    gaps = []
    for i, j in zip(order, order[1:]):
        need(target[j]-target[i] >= radius[i]+radius[j]+2, 'rank clearance')
        need(chosen[j]-chosen[i] >= 2, 'actual shared rank gap')
        if radius[i]+radius[j]:
            gaps.append(Q(target[j]-target[i]-2, radius[i]+radius[j]))
    support = [i for i, defect in enumerate(defects) if defect]
    need(set(support) <= set(range(N-t, N+t)), 'defects confined to seam')
    need(len(support) == rec['nonliteral'], 'recorded defect count')
    zback = y0+(seed-y0)/rho
    need(1 <= seed < H and 1 <= zback < H, 'two anchor source coordinates')
    need(min(margins) > Q(2)**170 and min(gaps) > Q(2)**170,
         'large exact capacity margins')
    summary = dict(label=rec['label'], multiplier=m, offset=1, N=N, L=L, K=K, E=E,
                   B=B, H_approx=float(H), y0_approx=float(y0), q_bits=q.bit_length(),
                   unique_record=0, unique_first_collision=True, free_vertices=len(free),
                   nonliteral_rows=len(support), defect_support=support,
                   interval_ratio_log2_floor=log2_floor(min(margins)),
                   rank_ratio_log2_floor=log2_floor(min(gaps)),
                   forward_source=seed, backward_source_approx=float(zback))
    data = dict(word=w, N=N, L=L, m=m, seed=seed, rho=rho, y0=y0, t=t,
                fw=fw, fs=fs, bw=bw, bs=bs, points=points)
    return summary, data


def stability(old, new):
    need(old['rho'] == new['rho'], 'fixed period/exponent contraction')
    N0, N1 = old['N'], new['N']
    need(N1 > N0 and old['word'][:N0] == new['word'][:N0], 'forward extension')
    m, seed, rho = old['m'], old['seed'], old['rho']
    b0 = Q(old['fw'][-1])/old['fs'][-1]-seed
    b1 = Q(new['fw'][-1])/new['fs'][-1]-seed
    added = sum((1/(m*u) for u in new['fs'][N0:N1]), Q(0))
    need(b1-b0 == added, 'normalized forward carry increments')
    e0 = seed-Q(old['bw'][-1])/old['bs'][-1]
    e1 = seed-Q(new['bw'][-1])/new['bs'][-1]
    old_backward = old['word'][N0:][::-1]
    new_backward = new['word'][N1:][::-1]
    J = 0
    while J < min(len(old_backward), len(new_backward)) and old_backward[J] == new_backward[J]:
        J += 1
    gamma = 1/old['bs'][J]
    need(abs(e1-e0) < gamma, 'shared inverse prefix carry bound')
    delta = new['y0']-old['y0']
    need(delta == (rho*added+e1-e0)/(1-rho), 'fixed-contraction stability identity')
    bound = (rho*added+gamma)/(1-rho)
    need(abs(delta) < bound, 'stability bound')
    anchors = [p for p in new['points']
               if (p[0] == 'F' and p[1] <= new['N']-new['t'])
               or (p[0] == 'B' and p[1] <= new['L']-new['t'])]
    old_points = {(p[0], p[1]): p for p in old['points']}
    need(all(old_points[(p[0],p[1])] == p for p in anchors), 'anchors shared exactly')
    low, high, low_pairs, high_pairs = chamber(anchors)
    displacement = old['y0']-seed
    need(low < displacement < high, 'old fixed point inside new anchor chamber')
    margin = min(displacement-low, high-displacement)
    need(bound < margin, 'carry perturbation stays in anchor chamber')
    need(bound < Q(2)**-300, 'small exact displacement perturbation')
    return dict(shared_inverse_rows=J, forward_rows_added=N1-N0,
                shift=str(delta), shift_bound=str(bound),
                shift_bound_log2_floor=log2_floor(bound),
                absolute_shift_log2_floor=log2_floor(abs(delta)),
                anchor_lower=str(low), anchor_upper=str(high),
                anchor_lower_approx=float(low), anchor_upper_approx=float(high),
                chamber_margin=str(margin),
                chamber_margin_log2_floor=log2_floor(margin),
                shared_anchor_count=len(anchors), anchor_order_stable=True)


def controls():
    results = []
    cases = [(1,3,1,1),(5,3,-1,2),(17,3,-1,7),(13,5,1,3),(17,5,1,3),
             (19,3,5,3),(23,3,5,3),(187,3,5,17),(347,3,5,17),(217,3,59,6)]
    for seed,m,c,length in cases:
        values, w, value = [], [], seed
        while value not in values:
            need(0 < value and value % 2 and len(values) < 10000, 'literal control')
            values.append(value)
            raw = m*value+c
            need(raw > 0 and raw % 2 == 0, 'control positive even numerator')
            e = (raw & -raw).bit_length()-1
            w.append(e)
            value = raw >> e
        need(value == seed and len(w) == length, 'control closes as retained')
        D = (1 << sum(w))-m**len(w)
        S, numerator = 0, 0
        for e in w:
            numerator = m*numerator+(1 << S)
            S += e
        need(D*seed == c*numerator, 'signed offset closure identity')
        need((D > 0) == (c > 0), 'contraction sign follows forcing sign')
        # Split the actual control after its first row. Forward and inverse
        # endpoint functions already agree at the ordinary seed, so the
        # nonzero first-collision premise of the shadow lemma is absent.
        fw_endpoint = (m*seed+c) >> w[0]
        back_endpoint = seed
        for e in w[1:][::-1]:
            back_endpoint, remainder = divmod((back_endpoint << e)-c, m)
            need(remainder == 0, 'control inverse literal')
        need(fw_endpoint == back_endpoint, 'control collision already at zero')
        results.append(dict(seed=seed,multiplier=m,offset=c,K=len(w),
                            contracting=D>0,literal_unit=c==1,
                            unit_normalization_denominator=abs(c)//gcd(seed,c),
                            seam_displacement=0,nonzero_collision_premise=False))
    need(len(results) == 10, 'all required literal controls')
    return results


def early_counterexample(old):
    w = old['word'][:232]+old['word'][-13:]
    K, E, N, L, m, seed = len(w), sum(w), 232, 13, 5, 7
    need((K,E) == (245,569), 'early counterexample word')
    fw, fs, bw, bs = paths(w,N,m,seed)
    pts = [('F',i,x,fs[i]) for i,x in enumerate(fw)]
    pts += [('B',j,bw[j],bs[j]) for j in range(1,L+1)]
    low, high, low_pairs, high_pairs = chamber(pts)
    d = Q(fw[-1]-bw[-1])/(bs[-1]-fs[-1])
    need(d == high and high_pairs == [[('B',13),('F',232)]],
         'unique terminal first collision in early word')
    D = (1 << E)-m**K
    a, b, S = 1, 0, 0
    phase = 241
    for i,e in enumerate(w):
        if i == phase:
            u,beta = Q(a,1 << S),Q(b,1 << S)
        b = m*b+(1 << S)
        a *= m
        S += e
    first = b
    need(Q(first,D) == seed+d, 'early collision gives rational fixed point')
    for e in w[:phase]:
        b,remainder = divmod(m*b+D,1 << e)
        need(remainder == 0, 'early rational row')
    H = Q(K*(1 << E),m*D)
    B = 2
    while 1 << (B-2) < H:
        B += 1
    need(B == 12 and min(N,L) >= B-1, 'early word full depth fits')
    t = B-1
    M = (1 << (sum(w[(phase+j) % K] for j in range(t))+1))*m**t
    residue = b*pow(D,-1,M) % M
    lower,upper = u+beta,u*H+beta
    lower_int = -(-lower.numerator//lower.denominator)
    upper_int = -(-upper.numerator//upper.denominator)-1
    need((lower_int,upper_int,residue,M) ==
         (4656,1779302,167772160000023059,209715200000000000),
         'exact empty cylinder certificate')
    need(0 < lower_int <= upper_int < residue < M, 'no residue representative in interval')
    return dict(K=K,E=E,N=N,L=L,B=B,phase=phase,first_collision=True,
                lower=lower_int,upper=upper_int,residue=residue,modulus=M,capacity=0)
