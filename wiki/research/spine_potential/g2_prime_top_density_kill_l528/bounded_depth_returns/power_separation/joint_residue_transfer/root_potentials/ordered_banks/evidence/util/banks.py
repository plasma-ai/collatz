"""Exact first tests for run-bank truncation and the source-residue repair.

Author evidence, not an independent verification or an asymptotic proof.
Every tested prefix is from one fixed ordinary source. Symbolic huge-power
witnesses are tested modulo the full prefix modulus, without expanding 3^M.
"""
import importlib.util
import itertools
import json
import math
from pathlib import Path

BASE = next(p for p in Path(__file__).resolve().parents if p.name == 'bounded_depth_returns')
ASSETS = BASE / 'power_separation/joint_residue_transfer/root_potentials/evidence/assets'


from .common import require as req


def v2(z):
    z = abs(z)
    req(z != 0, 'nonzero valuation argument')
    return (z & -z).bit_length() - 1


def in_d(z):
    return z >= 4 and v2(z) in (2, 3)


def forward(z, q=3, sign=1):
    d = v2(z)
    req(d in (2, 3), 'literal departure depth')
    y, r = divmod(q**d * z + sign * 2**d, 2**(d+1))
    req(r == 0, 'literal integral block')
    return y, d


def data(word, q=3, sign=1):
    t = o = e = 0
    for d in word:
        e = q**d * e + sign * 2**(t+d)
        t += d+1
        o += d
    return t, o, e


def source_residue(word, terminal=3):
    t, o, e = data(word)
    n = t+terminal+1
    mod = 1 << n
    r = ((1 << (t+terminal))-e) * pow(3, -o, mod) % mod
    return r, n, t, o, e


def dlog3(target, precision):
    req(precision >= 3 and target % 8 in (1, 3), 'power-of-three component')
    m = 0 if target % 8 == 1 else 1
    for j in range(4, precision+1):
        mod = 1 << j
        if pow(3, m, mod) != target % mod:
            m += 1 << (j-3)
        req(pow(3, m, mod) == target % mod, 'unique exponent lift')
    return m


def replay_word(z, word, terminal=3, q=3, sign=1):
    for d in word:
        req(in_d(z) and v2(z) == d, 'literal word')
        z, got = forward(z, q, sign)
        req(got == d and in_d(z), 'accepted endpoint')
    req(v2(z) == terminal, 'literal terminal depth')
    return z


def triplets():
    out = []
    for n, p in ((1,1),(1,2),(2,1),(2,2),(3,1),(4,1),(1,8),(1,16),(1,32)):
        word = (3,)*n + (2,)*p
        r, prec, t, o, e = source_residue(word, 3)
        req((r+4) % 4 == 0, 'near-power residue')
        target = ((r+4)//4) % (1 << (prec-2))
        m = dlog3(target, prec-2)
        req(m > 0 and m % 2 == 1, 'positive odd exponent')
        mod = 1 << (t+4)
        r0 = 4*(pow(3, m, mod)-1) % mod
        req(r0 == r, 'fixed power source realizes the entire cylinder')
        # A positive representative of the cylinder checks every depth. The
        # actual source is fixed as 4*(3^m-1), not replaced between cuts.
        replay_word(r if r >= 4 else r+mod, word)
        prec_lam = 4*n+3*p+1
        mod_lam = 1 << prec_lam
        terms_mod = (11*pow(3, m+3*n, mod_lam) % mod_lam,
                     -9*pow(3, 3*n, mod_lam) % mod_lam,
                     9*pow(2, 4*n, mod_lam) % mod_lam)
        full_v = v2(sum(terms_mod) % mod_lam)
        pair_v = [v2((terms_mod[i]+terms_mod[j]) % mod_lam)
                  for i,j in ((0,1),(0,2),(1,2))]
        req(full_v == 4*n+3*p, 'full triple valuation')
        req(pair_v == [4*n,0,0], 'all two-term valuations')
        rec = dict(n=n,p=p,M=m,prefix_precision=prec,full_v2=full_v,
                   pair_v2=pair_v,loss_to_best_pair=3*p)
        if m <= 200000:
            source = 4*(3**m-1)
            y = replay_word(source, (3,)*n, 2)
            end = replay_word(source, word)
            terms = (11*3**(m+3*n), -9*3**(3*n), 9*2**(4*n))
            lam = sum(terms)
            req(lam*4 == 11*(1 << (4*n))*(y+4), 'three-term boundary identity')
            req(v2(lam) == full_v, 'expanded exact valuation')
            req(all(sum(terms[i] for i in subset) != 0
                    for k in (1,2,3) for subset in itertools.combinations(range(3),k)),
                'no vanishing subsum')
            rec.update(expanded=True,source_bits=source.bit_length(),end_bits=end.bit_length())
        else:
            rec['expanded'] = False
        out.append(rec)
    return out


def power_triplets():
    """The same all-pairs failure inside the brief's literal Z_a family."""
    out = []
    for n,p in ((1,1),(1,2),(2,1),(2,2),(3,1),(1,8),(1,16),(1,32)):
        word=(3,)*n+(2,)*p
        r,prec,t,o,e=source_residue(word,3)
        modulus=1 << (prec+1)
        target=(1+22*r*pow(7,-1,modulus)) % modulus
        k0=dlog3(target,prec+1)
        period=1 << (prec-1)
        k=k0+period*((5-k0)*pow(period,-1,15) % 15)
        while k < 20:
            k += 15*period
        a=(k-2)//3
        req(k == 3*a+2 and a >= 6 and a%5 == 1,'literal Z_a parameter')
        power_mod=pow(3,k,modulus)
        zr=(7*(power_mod-1)//2)*pow(11,-1,1 << prec) % (1 << prec)
        req(zr == r,'original power realizes the entire future cylinder')
        replay_word(r,word)
        mod_lam=1 << (t+4)
        terms=(7*pow(3,k+3*n,mod_lam) % mod_lam,
               9*pow(3,3*n,mod_lam) % mod_lam,
               72*pow(2,4*n,mod_lam) % mod_lam)
        full=v2(sum(terms)%mod_lam)
        pairs=[v2((terms[i]+terms[j])%mod_lam) for i,j in ((0,1),(0,2),(1,2))]
        req(full == 4*n+3*p+3 and pairs == [4*n+3,0,0], 'literal power all-pairs loss')
        rec=dict(n=n,p=p,a=a,k=k,prefix_precision=prec,full_v2=full,pair_v2=pairs,
                 loss_to_best_pair=3*p)
        if k <= 1000000:
            power=3**k
            z0,rem=divmod(7*(power-1),22)
            req(rem == 0,'ordinary exact-power boundary')
            y=replay_word(z0,(3,)*n,2)
            end=replay_word(z0,word)
            lam=7*3**(k+3*n)+9*3**(3*n)+72*2**(4*n)
            req(lam == 22*(1 << (4*n))*(y+4),'literal power triple identity')
            req(v2(lam)==full,'expanded power valuation')
            def kb(z):
                b=z.bit_length()-1
                cap=1 << (b+1)
                j=max(0,int((b+1)/math.log2(3)))
                while 3**j <= cap:
                    j += 1
                while j > 0 and 3**(j-1) > cap:
                    j -= 1
                return j
            pred=(8*z0-4)//9
            req((8*z0-4)%9 == 0 and in_d(pred),'last literal inverse two')
            K=kb(z0)
            s=k-K
            kappa=K-kb(pred)
            delta=z0.bit_length()-pred.bit_length()
            req(s in (0,1) and 0 <= s < 2-kappa,'first-boundary guard')
            rec.update(expanded=True,boundary_bits=z0.bit_length(),end_bits=end.bit_length(),
                       guard=[s,2,kappa,delta,3])
        else:
            rec['expanded']=False
        out.append(rec)
    return out


def bank_trace(source, label, q=3, max_blocks=200000):
    """Last two chronological switch terms of the F_2 bank, not a fit.

    For q=3, N=11*2^T*(z+4); the last 3-run contributes
    36*2^s*(16^n-27^n)*3^(later odd count), with valuation s+2.
    The complete bank is computed independently from the current endpoint.
    """
    z = source
    t = o = 0
    word = []
    previous = None
    last3start = None
    best = None
    runs = 0
    while in_d(z):
        if last3start is not None:
            full = t+v2(z+4)
            pair = last3start+2
            loss = full-pair
            row = dict(time=t,odd=o,full_v2=full,pair_v2=pair,loss=loss,
                       prefix=''.join(word) if len(word)<100 else None)
            if best is None or loss > best['loss']:
                best = row
        y, d = forward(z,q)
        if not in_d(y):
            break
        if d != previous:
            runs += 1
            if d == 3:
                last3start = t
        previous = d
        t += d+1
        o += d
        word.append(str(d))
        z = y
        req(len(word) < max_blocks, 'finite replay budget')
    return dict(label=label,source_bits=source.bit_length(),blocks=len(word),
                accepted_time=t,runs=runs,worst=best)


def fixtures():
    records = json.loads((ASSETS/'ordinary_roots.json').read_text())
    out = [bank_trace(row['root'],str(row['root'])) for row in records]
    for a in (40806,1778076):
        power = 3**(3*a+2)
        z = 7*(power-1)//22
        rec = bank_trace(z,f'Z_{a}')
        rec['a'] = a
        out.append(rec)
    for name in ('weak_fake','strong_fake'):
        obj = json.loads((BASE/'terminal_bank/evidence/assets'/f'{name}.json').read_text())
        U = int(obj['U_hex'],16)
        out.append(bank_trace(7*(U-1)//22,name))
    spec = importlib.util.spec_from_file_location('ordered_bank_cuts',BASE/'power_separation/joint_residue_transfer/evidence/util/cuts.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for w,n,c in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,2,3),213,940),((2,3,3),33,2512),((2,3,3),37,2044)):
        fixture = module.periodic_fixture(w,n,c)
        req(fixture is not None, 'literal periodic first boundary')
        info,z = fixture
        rec = bank_trace(z, f'period{w},n={n},C={c}')
        rec['guard'] = [info[k] for k in ('s','d','kappa','delta','e')]
        out.append(rec)
    return out


def census():
    B = 1 << 64
    stack = [(0,0,0,0,(),None,None)]
    nodes = accepted = 0
    best = None
    while stack:
        t,o,r,z,word,previous,last3start = stack.pop()
        nodes += 1
        p3 = 3**o
        for d in (2,3):
            mod = 1 << (d+1)
            k = ((1 << d)-z)*pow(p3,-1,mod) % mod
            r2 = r+(k << t)
            t2 = t+d+1
            if r2 >= B or t2 > 132:
                continue
            z2 = z+p3*k
            if z2 < 4:
                continue
            y = (3**d*z2+2**d) >> (d+1)
            s = t if d == 3 and previous != 3 else last3start
            w2 = word+(d,)
            stack.append((t2,o+d,r2,y,w2,d,s))
            if in_d(y) and s is not None:
                accepted += 1
                loss = t2+v2(y+4)-s-2
                if best is None or loss > best['loss']:
                    best = dict(source=r2,word=''.join(map(str,w2)),time=t2,
                                full_v2=t2+v2(y+4),pair_v2=s+2,loss=loss,
                                terminal=v2(y))
    req(nodes == 720095, 'same complete finite census domain')
    replay_word(best['source'],tuple(map(int,best['word'])),best['terminal'])
    return dict(nodes=nodes,accepted_with_a_three_run=accepted,worst=best)


def least_core(word,terminal,m):
    r,n,t,o,e = source_residue(word,terminal)
    mod = 1 << n
    hm = (r+4)*pow(3,-m,mod) % mod
    pm = 3**m
    lower = (8+pm-1)//pm
    if hm < lower:
        hm += ((lower-hm+mod-1)//mod)*mod
    if hm % 3 == 0:
        hm += mod
    source = pm*hm-4
    req(source >= 4 and source % mod == r and hm % 3 != 0, 'least source core')
    z,rem = divmod(3**o*source+e,1 << t)
    req(rem == 0 and in_d(source) and in_d(z) and v2(z)==terminal,'residue endpoint')
    return hm,source,z,t,o


def coupled_source_test(depth=12):
    # 3^12 > 2^19 gives a=0.7*log2(3)-1 > 13/120.
    # Seed excess <= T/36 - 13*m/120 - .7*log2(h) + .7.
    # Thus m >= (10*T+252)/39 is automatically safe for any h>=1.
    req(3**12 > 2**19, 'rational logarithm enclosure')
    tested = words = 0
    worst = None
    per_length = []
    for length in range(depth+1):
        count = 0
        local_worst = None
        for word in itertools.product((2,3),repeat=length):
            t,o,e = data(word)
            mcap = (10*t+252)//39
            for terminal in (2,3):
                words += 1
                for m in range(mcap+1):
                    h,source,z,_,_ = least_core(word,terminal,m)
                    U = 5*(m+o)-3*t
                    req(U <= 0 or (1 << (2*U)) <= z**7, 'seed HG at the least permitted ordinary core')
                    if length <= 4:
                        req(replay_word(source,word,terminal)==z,'source residue gives every literal cut')
                    tested += 1
                    count += 1
                    slack = .7*math.log2(z)-U/5
                    rec = dict(word=''.join(map(str,word)),terminal=terminal,m=m,h=h,
                               source=source,z=z,U=U,slack=slack)
                    if worst is None or slack < worst['slack']:
                        worst = rec
                    if local_worst is None or slack < local_worst['slack']:
                        local_worst = rec
        per_length.append(dict(length=length,tested=count,worst=local_worst))
    return dict(maximum_blocks=depth,word_terminal_pairs=words,least_cores_tested=tested,
                worst=worst,per_length=per_length)


def controls():
    y,d = forward(4,3,-1)
    req(y == 4 and d == 2, 'signed positive fixed point')
    req(4-4 == 0,'signed pure-run form is zero')
    word = (3,3,2,2,2,3)
    end = replay_word(14743768,word,2,q=5)
    req(end == 214550063188, 'literal quinary endpoint')
    t,o,_ = data(word,q=5)
    req(5**(7*o) > 2**(10*o+t),'quinary envelope consumer has negative gain')
    # Growing coefficients defeat a uniform epsilon-height S-unit inference.
    growing = []
    for n in (3,13,23,53,103):
        h = (2**n+3)//11
        req(11*h == 2**n+3 and h%2 == 1 and h%3 != 0,'moving coefficient family')
        req(11*h*3-9 == 3*2**n and v2(11*h*3-9)==n,'linear-height valuation')
        growing.append(dict(N=n,M=1,h=h,valuation=n))
    return dict(signed_fixed=4,quinary_end=end,quinary_time=t,quinary_odd=o,
                moving_coefficient_counterexamples=growing)


def repairs():
    """First tests for the two-run seed proof and charged first-run bound.

    The all-parameter proof is on the owning mathematical pages. C=0 for the Subspace-Theorem
    consequence and the three-run bound is only a finite experiment here.
    """
    sources = two_cuts = three_cuts = 0
    q_exceptions = []
    three_exceptions = []
    for m in range(129):
        for h in range(1,256,2):
            if h % 3 == 0:
                continue
            a = 3**m*h
            u = 4*a-4
            if not in_d(u) or v2(u) != 3:
                continue
            sources += 1
            X = 11*a
            q = v2(X-9)
            # q <= log2(11h) + (1/2)log2(X), with zero trial constant.
            if (1 << (2*q)) > (11*h)**2*X:
                q_exceptions.append(dict(m=m,h=h,q=q))
            z = u
            t = o = 0
            runs = 0
            prev = None
            while in_d(z):
                U = 5*(m+o)-3*t
                ok = U <= 0 or (1 << (2*U)) <= z**7
                if runs <= 2:
                    req(ok,'all tested two-run seed bounds')
                    two_cuts += 1
                if runs <= 3:
                    three_cuts += 1
                    if not ok:
                        three_exceptions.append(dict(m=m,h=h,t=t,o=o,z=z,U=U))
                y,d = forward(z)
                if not in_d(y):
                    break
                nr = runs+(d != prev)
                if nr > 3:
                    break
                runs = nr
                prev = d
                z = y
                t += d+1
                o += d
    return dict(sources=sources,two_run_cuts=two_cuts,three_run_cuts=three_cuts,
                first_run_zero_constant_exceptions=q_exceptions,
                three_run_zero_constant_exceptions=three_exceptions)
