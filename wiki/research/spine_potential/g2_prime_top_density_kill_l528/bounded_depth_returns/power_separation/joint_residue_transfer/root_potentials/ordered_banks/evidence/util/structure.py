"""Exact tests for the ordered full-bank induction and flat least cores.

No finite check certifies the Subspace-Theorem induction or its ineffective
constants. The checks here target its identities and structural hypotheses.
"""
from fractions import Fraction
import itertools
import json
import math

from . import banks as old



def vp(x, p):
    old.req(x != 0, 'nonzero valuation argument')
    x = abs(x)
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def bank(source, word, terminal):
    old.req(word and word[0] == 3, 'attaining-word orientation')
    z = old.replay_word(source, word, terminal)
    m = vp(source+4, 3)
    h = (source+4)//(4*3**m)
    old.req(h % 2 == 1 and h % 3 != 0, 'one fixed odd ordinary core')
    t, o, _ = old.data(word)
    runs = []
    s = a = i = 0
    while i < len(word):
        d = word[i]
        n = 1
        while i+n < len(word) and word[i+n] == d:
            n += 1
        if d == 3:
            runs.append((s, a, n))
        s += (d+1)*n
        a += d*n
        i += n
    last_s, last_a, last_n = runs[-1]
    tail = o-last_a-3*last_n
    x = 11*h*3**(m+o-tail-2)
    terms = []
    for s, a, n in runs:
        terms.append(-(1 << s)*3**(o-a-tail))
        terms.append((1 << (s+4*n))*3**(o-a-3*n-tail))
    total = x+sum(terms)
    lhs = 11*(1 << (t-2))*(z+4)
    old.req(total*3**(tail+2) == lhs, 'entire normalized bank identity')
    old.req(total > 0 and vp(total, 3) == 0, 'positive nonzero normalized bank')
    old.req(old.v2(total) == t+old.v2(z+4)-2, 'all terminal precision retained')
    old.req(all(old.v2(terms[j]) < old.v2(terms[j+1])
                and vp(terms[j], 3) > vp(terms[j+1], 3)
                and abs(terms[j]) > abs(terms[j+1])
                for j in range(len(terms)-1)), 'strictly ordered complete bank')
    old.req(x > sum(-v for v in terms if v < 0), 'source dominates every negative subsum')
    old.req(math.gcd(x, *terms) == 1, 'unmerged primitive projective vector')
    return dict(source=source, z=z, m=m, h=h, t=t, o=o, tail=tail,
                x=x, terms=terms, total=total, three_runs=len(runs))


def check_groups(row, cuts):
    terms = row['terms']
    groups = []
    start = 0
    kappa = 1
    for end in cuts:
        group = sum(terms[start:end])
        a = old.v2(terms[start])
        b = vp(terms[end-1], 3)
        old.req(old.v2(group) == a and vp(group, 3) == b,
                'contiguous merge keeps both boundary valuations')
        coefficient = group // ((1 << a)*3**b)
        old.req(coefficient % 2 != 0 and coefficient % 3 != 0,
                'merged coefficient is a 2- and 3-adic unit')
        old.req(abs(group) <= abs(terms[start]) < row['x'],
                'source remains the archimedean maximum')
        kappa *= abs(coefficient)
        groups.append(group)
        start = end
    old.req(start == len(terms), 'whole bank partitioned')
    vector = [row['x'], *groups]
    old.req(min(old.v2(v) for v in vector) == 0
            and min(vp(v, 3) for v in vector) == 0,
            'unit projective norms at both finite places')
    product = Fraction(1)
    for v in vector:
        product *= Fraction(abs(v), (1 << old.v2(v))*3**vp(v, 3))
    old.req(product == 11*row['h']*kappa,
            'the arbitrary ordinary coefficient is charged once')
    product *= Fraction(1, 1 << old.v2(row['total']))
    old.req(product == Fraction(11*row['h']*kappa, 1 << old.v2(row['total'])),
            'exact Subspace-Theorem numerator')


def structures():
    cases = partitions = subsets = 0
    worst = None
    for length in range(1,9):
        for rest in itertools.product((2,3), repeat=length-1):
            word = (3,)+rest
            for terminal in (2,3):
                for m in (0,1,2,3,6,12,24):
                    _, source, _, _, _ = old.least_core(word, terminal, m)
                    row = bank(source, word, terminal)
                    terms = row['terms']
                    patterns = {tuple(range(1,len(terms)+1)), (len(terms),)}
                    for j in range(1,len(terms)):
                        patterns.add((j,len(terms)))
                    for cuts in sorted(patterns):
                        check_groups(row, cuts)
                        partitions += 1
                    if length <= 4:
                        whole = [row['x'], *terms]
                        for mask in range(1, 1 << len(whole)):
                            old.req(sum(v for j,v in enumerate(whole) if mask >> j & 1) != 0,
                                    'no nonempty vanishing subsum')
                            subsets += 1
                    # This records a necessary additive constant on a finite
                    # domain; it is not a candidate effective universal value.
                    excess = old.v2(row['total'])-math.log2(row['h'])-.1*math.log2(row['x'])
                    if worst is None or excess > worst['excess']:
                        worst = dict(word=''.join(map(str,word)), terminal=terminal,
                                     m=m,h=row['h'],source=source,q=old.v2(row['total']),
                                     three_runs=row['three_runs'],excess=excess)
                    cases += 1
    old.req(Fraction(13,120)-Fraction(1,198) == Fraction(409,3960), 'm margin')
    old.req(Fraction(7,10)-Fraction(5,144) == Fraction(479,720), 'core margin')
    return dict(cases=cases,contiguous_partitions=partitions,nonzero_subsums=subsets,
                largest_required_finite_constant=worst)


def flat():
    records = []
    for count in (1,2,3,4,8,16,32):
        word = (3,2)*count
        r, n, t, o, e = old.source_residue(word,3)
        target = (r+4)//4
        old.req(target % 8 in (1,3), 'near-power component')
        m = old.dlog3(target, n-2)
        old.req(m > 0, 'positive fixed exponent')
        for j in range(len(word)+1):
            prefix = word[:j]
            terminal = word[j] if j < len(word) else 3
            rr, nn, *_ = old.source_residue(prefix,terminal)
            modulus = 1 << nn
            old.req(4*pow(3,m,modulus)-4 == rr or
                    (4*pow(3,m,modulus)-4) % modulus == rr,
                    'the same original power at every cut')
            hmin = (rr+4)*pow(3,-m,modulus) % modulus
            old.req(hmin == 4, 'flat least core along every actual prefix')
        rec = dict(pairs=count,word=''.join(map(str,word)),m=m,core=4,
                   time=t,odd=o,precision=n,flat_cuts=len(word)+1)
        if m <= 200000:
            source=4*(3**m-1)
            old.replay_word(source,word,3)
            for j in range(len(word)+1):
                terminal=word[j] if j < len(word) else 3
                hmin,s,_,_,_=old.least_core(word[:j],terminal,m)
                old.req(hmin==4 and s==source,'literal flat least ordinary source')
            rec['expanded_source_bits']=source.bit_length()
        records.append(rec)
    return records


def monotone():
    tested = equal = jumps = 0
    for length in range(7):
        for word in itertools.product((2,3),repeat=length):
            for d in (2,3):
                for terminal in (2,3):
                    for m in range(9):
                        hp,*_ = old.least_core(word,d,m)
                        hc,*_ = old.least_core(word+(d,),terminal,m)
                        _,prec,*_ = old.source_residue(word,d)
                        old.req(hc >= hp and (hc-hp) % (1 << prec) == 0,
                                'compatible child refines the same original source class')
                        equal += hc == hp
                        jumps += hc != hp
                        tested += 1
    return dict(compatible_edges=tested,flat_edges=equal,strict_jumps=jumps)


def uniform():
    """First test of a linear exceptional-cost bound, not its proof."""
    counts = {}
    worst = None
    q_failures=[]
    t_failures=[]
    for length in range(1,13):
        tested = 0
        for rest in itertools.product((2,3),repeat=length-1):
            word=(3,)+rest
            t,o,_=old.data(word)
            k=sum(d==3 and (j==0 or word[j-1]==2) for j,d in enumerate(word))
            tail=0
            for d in reversed(word):
                if d != 2:
                    break
                tail += 2
            for terminal in (2,3):
                for m in range((10*t+252)//39+1):
                    h,source,z,_,_=old.least_core(word,terminal,m)
                    h0=h//4
                    old.req(h==4*h0 and h0%2==1,'fixed ordinary core normalization')
                    x=11*h0*3**(m+o-tail-2)
                    q=t+old.v2(z+4)-2
                    # Stronger q-version; theorem-to-HG only needs T.
                    defect=(q-math.log2(h0)-.1*math.log2(x))/k
                    if (1 << (10*q)) > h0**10*x*(1 << (50*k)):
                        q_failures.append(dict(word=''.join(map(str,word)),terminal=terminal,m=m,
                                               source=source,h0=h0,q=q,time=t,k=k))
                    if (1 << (10*t)) > h0**10*x*(1 << (50*k)):
                        t_failures.append(dict(word=''.join(map(str,word)),terminal=terminal,m=m,
                                               source=source,h0=h0,q=q,time=t,k=k))
                    if worst is None or defect > worst['per_run_cost']:
                        worst=dict(word=''.join(map(str,word)),terminal=terminal,m=m,
                                   source=source,h0=h0,q=q,time=t,k=k,per_run_cost=defect)
                    tested += 1
        counts[str(length)]=tested
    return dict(total=sum(counts.values()),per_length=counts,worst=worst,
                zero_constant_q_failures=q_failures,zero_constant_t_failures=t_failures,
                warning='finite least-core domain only; constants remain unproved')


def fixtures():
    import importlib.util
    inputs=[]
    for a in (40806,1778076):
        inputs.append((f'Z_{a}',7*(3**(3*a+2)-1)//22,None))
    for name in ('weak_fake','strong_fake'):
        obj=json.loads((old.BASE/'terminal_bank/evidence/assets'/f'{name}.json').read_text())
        inputs.append((name,7*(int(obj['U_hex'],16)-1)//22,None))
    spec=importlib.util.spec_from_file_location('ordered_fixture_cuts',old.BASE/'power_separation/joint_residue_transfer/evidence/util/cuts.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for w,n,c in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,2,3),213,940),
                  ((2,3,3),33,2512),((2,3,3),37,2044)):
        info,z=module.periodic_fixture(w,n,c)
        inputs.append((f'{w}:{n}:{c}',z,info))
    out=[]
    for label,root,info in inputs:
        z=root
        source=None
        word=()
        cuts=0
        actual=[]
        for _ in range(64):
            if not old.in_d(z):
                break
            y,d=old.forward(z)
            if not old.in_d(y):
                break
            actual.append(d)
            if source is None and d==3:
                source=z
            if source is not None:
                word += (d,)
                row=bank(source,word,old.v2(y))
                check_groups(row,(len(row['terms']),))
                cuts += 1
            z=y
        out.append(dict(label=label,root_bits=root.bit_length(),prefix=''.join(map(str,actual)),
                        ordered_bank_cuts=cuts,periodic_info=info))
    # The full new bank is not applied unchanged to either control.
    controls=old.controls()
    return dict(fixtures=out,controls=controls,cap='first 64 accepted blocks per nonpower')
