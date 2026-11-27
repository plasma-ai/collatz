"""Bounded exact first tests for the cut / stammering / real-strip attack.

This is finite author evidence, not independent verification. The record census
includes its final departure block, whose endpoint can leave D. Boundary
fixtures use only blocks whose endpoints remain in D. No finite check here
establishes an asymptotic separation bound.
"""
from fractions import Fraction as F
import importlib.util
import itertools
import json
import math
from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir())
BASE = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'


checks = Checker(quiet=True)

def need(ok, msg):
    if not checks.check(msg, bool(ok)):
        raise ValueError(msg)


def vp(x, p):
    x = abs(x)
    need(x > 0, 'nonzero valuation')
    if p == 2:
        return (x & -x).bit_length() - 1
    powers = [p]
    while powers[-1] ** 2 <= x and x % (powers[-1] ** 2) == 0:
        powers.append(powers[-1] ** 2)
    out = 0
    for j in range(len(powers) - 1, -1, -1):
        if x % powers[j] == 0:
            x //= powers[j]
            out += 1 << j
    return out


def core(x):
    return abs(x) // (2 ** vp(x, 2) * 3 ** vp(x, 3))


def data(word, p=3, sign=1):
    t = o = e = 0
    for d in word:
        e = p ** d * e + sign * 2 ** (t+d)
        t += d+1
        o += d
    return t, o, e


def replay(z, word, p=3, sign=1):
    for d in word:
        need(z > 0 and vp(z, 2) == d, 'literal departure')
        z, r = divmod(p ** d * z + sign * 2 ** d, 2 ** (d+1))
        need(r == 0, 'integral block')
    return z


def accepted(z, cap=64):
    word = []
    for _ in range(cap):
        if z < 4 or vp(z, 2) not in (2, 3):
            break
        d = vp(z, 2)
        y = replay(z, (d,))
        if y < 4 or vp(y, 2) not in (2, 3):
            break
        word.append(d)
        z = y
    return tuple(word)


def stammers(word):
    for nw in range(len(word)):
        for nu in range(1, (len(word)-nw)//2+1):
            u = word[nw:nw+nu]
            r = 1
            while word[nw+r*nu:nw+(r+1)*nu] == u:
                r += 1
            if r >= 2:
                yield word[:nw], u, r


def periodic_numerator(x, w, u, r, p=3, sign=1):
    tw, ow, ew = data(w, p, sign)
    tu, ou, eu = data(u, p, sign)
    q = p ** ou - 2 ** tu
    n = p ** ow*q*x + 2 ** tw*eu + ew*q
    z = replay(x, w+u*r, p, sign)
    need(p ** (r*ou)*n == 2 ** (tw+r*tu)*(q*z+eu), 'all repetitions, one source')
    need(n % 2 ** (tw+r*tu) == 0, 'literal stammering precision')
    if sign == 1:
        need(n > 0, 'positive periodic comparison')
        center = max(F(2 ** d, p ** d-2 ** (d+1)) for d in (2, 3))
        need(n <= p ** ow*q*(x+center), 'exact real cap')
    return n, q, (tw, ow, ew, tu, ou, eu)


def five_forms(x, a, power, b, den, w, u, r, power_core=None):
    """den*x=a*power+b; power need not be a power in the controls.

    Retain all five coordinates and compute the normalized product using
    their actual prime-to-six parts and their primitive gcd. No coefficient
    is declared to be an S-unit merely because there are five coordinates.
    """
    need(den*x == a*power+b, 'fixed original power interface')
    n, qper, info = periodic_numerator(x, w, u, r)
    tw, ow, ew, tu, ou, eu = info
    bw = b*3 ** ow+den*ew
    need(bw != 0, 'nonzero prefix coefficient')
    coords = [a*power*3 ** (ow+ou),
              -a*power*2 ** tu*3 ** ow,
              bw*3 ** ou, -bw*2 ** tu, den*eu*2 ** tw]
    need(sum(coords) == den*n, 'five-form identity retaining original power')
    gcd = math.gcd(*coords)
    # Factor the known power symbolically. Re-dividing a multi-million-bit
    # pure three-power by its three part at every cut is needlessly costly.
    if power_core is None:
        power_core = core(power)
    a_core = core(a)*power_core
    tax_numer = a_core**2 * core(bw)**2 * core(den*eu)
    tax, remainder = divmod(tax_numer, core(gcd)**5)
    need(remainder == 0, 'all common outside primes removed five times')
    qeff = vp(den*n,2)-vp(coords[0],2)
    # Product of five forms over infinity, two, three is
    # tax * 2^(-qeff) / H^5, with H=max(abs(primitive)).
    height = max(abs(v) for v in coords)//gcd
    lower = tw+r*tu-ow*math.log2(3)-math.log2(qper)
    # Repair: reduce the rational periodic centre before taking two forms.
    period_gcd=math.gcd(qper,eu)
    qr,er=qper//period_gcd,eu//period_gcd
    xx=a*power*qr*3 ** ow
    yy=qr*bw+den*er*2 ** tw
    need(xx+yy == den*n//period_gcd, 'reduced two-form identity')
    need(qr%2 == 1 and qr%3 != 0 and math.gcd(qr,er)==1,
         'canonical odd reduced denominator')
    d=u[0]
    twd,owd,ewd=data(w+(d,))
    ynext=qr*(b*3 ** owd+den*ewd)+den*er*2 ** twd
    kd=2 ** d*qr-(3 ** d-2 ** (d+1))*er
    need(ynext==3 ** d*yy+den*2 ** tw*kd,
         'target transport at the next actual cut, one original power')
    need(4*qr-er>=0 and 8*qr-11*er<=0,'opposite signs of the two target carries')
    if yy:
        gg=math.gcd(xx,yy)
        tax2=(core(a)*power_core*qr*core(yy))//core(gg)**2
        qeff2=vp(xx+yy,2)-vp(xx,2)
        height2=max(abs(xx),abs(yy))//gg
        if max(abs(xx),abs(yy)).bit_length()<4096:
            px,py=xx//gg,yy//gg
            direct=F(abs(px*py),height2**2)
            direct*=F(1,2 ** (vp(px+py,2)+vp(py,2)))
            direct*=F(1,3 ** (vp(px,3)+vp(py,3)))
            expected=F(tax2,height2**2)*F(2) ** (-qeff2)
            need(direct==expected,'direct normalized three-place product')
        repair=dict(reduced_denominator=qr,reduced_numerator=er,
                    target_core=core(yy),coefficient_tax_log2=math.log2(tax2),
                    q_effective=qeff2,primitive_height_log2=math.log2(height2),
                    eps01_margin=qeff2-math.log2(tax2)-.1*math.log2(height2))
    else:
        repair=dict(zero_target=True,valuation=vp(xx,2))
    return dict(W=''.join(map(str,w)), U=''.join(map(str,u)), repetitions=r,
                prefix_time=tw+r*tu, primitive_height_log2=math.log2(height),
                coefficient_tax_log2=math.log2(tax), q_effective=qeff,
                eps01_margin=qeff-math.log2(tax)-.1*math.log2(height),
                trivial_source_log2_lower=lower,
                trivial_slack=math.log2(x+4)-lower,
                prefix_core=core(bw), period_core=core(den*eu),repair=repair)


def record_tests():
    rows = []
    checked = cuts = 0
    assets = BASE / 'power_separation/joint_residue_transfer/root_potentials/evidence/assets/ordinary_roots.json'
    for row in json.loads(assets.read_text()):
        x = row['root']
        original_word = row['word_including_exit']
        word = tuple(map(int, original_word))
        end = replay(x, word)
        departure_time=data(word)[0]
        original_endpoint_in_d=(end>=4 and vp(end,2) in (2,3))
        if not original_endpoint_in_d:
            # The census counted a legal departing block even when its
            # endpoint was the first exit. P5 future time excludes it.
            word=word[:-1]
            end=replay(x,word)
            need(end>=4 and vp(end,2) in (2,3),'corrected accepted endpoint')
        # Derive every completed maximal-run cut directly, including the
        # departing final run. Only continuing cuts enter the two-term test.
        z = x
        j = 0
        while j < len(word):
            d = word[j]
            n = 1
            while j+n < len(word) and word[j+n] == d:
                n += 1
            if j+n < len(word):
                f = z+4 if d == 2 else 11*z+8
                need(vp(f,2)//(d+1) == n, 'exact maximal-run length')
                cof = f//2 ** ((d+1)*n)
                need(vp(cof,2) == 2, 'continuing cut cofactor')
                gamma = cof//4
                y = replay(z, (d,)*n)
                if d == 2:
                    form = 11*3 ** (2*n-2)*gamma-1
                    need(11*y+8 == 36*form, 'two-to-three cut')
                else:
                    form = 3 ** (3*n-2)*gamma+1
                    need(11*(y+4) == 36*form, 'three-to-two cut')
                other = 3 if d == 2 else 2
                need(vp(form,2)+2 == vp(11*y+8 if other==3 else y+4,2),
                     'full next-centre precision')
                cuts += 1
            z = replay(z, (d,)*n)
            j += n
        alpha = vp(x+4,3)
        h = (x+4)//3 ** alpha
        rr = [five_forms(x,h,3 ** alpha,-4,1,w,u,r,power_core=1)
              for w,u,r in stammers(word)]
        checked += len(rr)
        rows.append(dict(source=x, census_word=original_word,word=''.join(map(str,word)),
                         census_endpoint_in_D=original_endpoint_in_d,
                         census_departure_time=departure_time,accepted_time=data(word)[0],
                         accepted_ratio=data(word)[0]/math.log2(x),
                         comparisons=len(rr),
                         best_trivial=max(rr,key=lambda a:a['trivial_source_log2_lower']) if rr else None,
                         best_product=max(rr,key=lambda a:a['eps01_margin']) if rr else None))
    return dict(records=rows, comparisons=checked, continuing_cuts=cuts)


def fixture_tests():
    spec = importlib.util.spec_from_file_location('cut_fixture6', BASE/'power_separation/joint_residue_transfer/evidence/util/cuts.py')
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    inputs = []
    for a in (40806,1778076):
        power = 3 ** (3*a+2)
        x = 7*(power-1)//22
        inputs.append((f'Z_{a}',x,7,power,-7,22,None,1))
    for name in ('weak_fake','strong_fake'):
        row=json.loads((BASE/f'terminal_bank/evidence/assets/{name}.json').read_text())
        power=int(row['U_hex'],16)
        inputs.append((name,7*(power-1)//22,7,power,-7,22,None,core(power)))
    for u,n,a in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                   ((2,2,3),149,352),((2,2,3),213,940),
                   ((2,3,3),33,2512),((2,3,3),37,2044)):
        got=c.periodic_fixture(u,n,a)
        need(got is not None,'literal first-boundary guards')
        info,x=got
        inputs.append((f'{u}:{n}:{a}',x,a,3 ** (n*info['o']),-info['E_u'],info['Q'],info,1))
    rows=[]
    for label,x,a,power,b,den,info,power_core in inputs:
        word=accepted(x)
        cases=[five_forms(x,a,power,b,den,w,u,r,power_core) for w,u,r in stammers(word)]
        # Every actual first future prefix also gets an unrepeated period
        # comparison. These are identity checks, not repeated-word evidence.
        singles=[five_forms(x,a,power,b,den,(),word[:j],1,power_core) for j in range(1,len(word)+1)]
        rows.append(dict(label=label,source_bits=x.bit_length(),word=''.join(map(str,word)),
                         original_power_outside_height=math.log2(power_core),
                         periodic_guard=info, repeated_comparisons=len(cases),
                         best_repeated=max(cases,key=lambda a:a['eps01_margin']) if cases else None,
                         single_comparisons=len(singles),
                         best_single=max(singles,key=lambda a:a['eps01_margin']) if singles else None))
    return rows


def relaxation_test():
    lo, hi = F(19,12),F(8,5)
    height = F(4096)
    rows=[]
    power=F(0)
    t=o=k=0
    for j in range(4096):
        d=3 if j%2==0 else 2
        n=j+1
        consumption=(d+1)*n
        cofactor=height-power
        need(consumption<=cofactor,'seesaw is weaker than unused cofactor height')
        rows.append((height,power,cofactor,consumption))
        height += (d*lo-(d+1))*n
        power=d*hi*n
        t+=consumption
        o+=d*n
        k+=int(d==3)
    windows=0
    for h in range(1,13):
        constant=4*h*h+3*(4*h+F(24,5))**2
        for j in range(len(rows)-h+1):
            total=sum(a[3] for a in rows[j:j+h])
            need(total<=rows[j][2]+constant,'fixed-arity window with explicit constant')
            windows+=1
    # Use the upper log(3) bound in the desired global RHS: its positive
    # defect is then certified, without a floating logarithm.
    defect=F(t)-F(11,10)*4096-F(o,10)*hi-5*k
    need(defect>0,'global uniform-cost defect in the relaxed model')
    return dict(runs=len(rows),max_run_blocks=len(rows),windows=windows,time=t,odd=o,
                three_runs=k,initial_height=4096,
                certified_global_defect_lower=str(defect),
                warning='formal heights only; not an ordinary integer orbit')


def literal_longs():
    rows=[]
    for nr in (2,4,8,16,32,64):
        word=tuple(d for j in range(nr) for d in ((3 if j%2==0 else 2),)*(j+1))
        t,o,e=data(word)
        terminal=3 if word[-1]==2 else 2
        modulus=2 ** (t+terminal+1)
        x=((2 ** (t+terminal)-e)*pow(3,-o,modulus))%modulus
        need(x>=4,'positive least ordinary source')
        z=replay(x,word)
        need(vp(z,2)==terminal,'literal terminal guard')
        # Every cut below belongs to this one root, not the least source
        # chosen independently for a shorter prefix.
        y=x
        offset=0
        for j in range(nr):
            d=3 if j%2==0 else 2
            n=j+1
            f=y+4 if d==2 else 11*y+8
            need(vp(f,2)//(d+1)==n,'literal long-run pattern')
            y=replay(y,(d,)*n)
            offset+=n
        need(y==z,'same original root through all long runs')
        rows.append(dict(runs=nr,time=t,source_bits=x.bit_length(),
                         source_log2_over_time=math.log2(x)/t,
                         source_exceeds_relaxed_height4096=(x>2 ** 4096)))
    return rows


def strip_tests():
    results=[]
    for p in (3,5):
        quantum=4*p*p*(p-2)
        pairs=0
        min_gap=None
        for length in range(2,11):
            groups={}
            for word in itertools.product((2,3),repeat=length):
                t,o,e=data(word,p)
                groups.setdefault((t,o),[]).append((e,word))
            for (t,o),group in groups.items():
                group.sort()
                need(len({e for e,_ in group})==len(group),'offset injection at fixed slope')
                for a,b in zip(group,group[1:]):
                    gap=b[0]-a[0]
                    need(gap%quantum==0,'equal-slope offset quantum')
                    if min_gap is None or gap<min_gap['gap']:
                        min_gap=dict(gap=gap,left=''.join(map(str,a[1])),right=''.join(map(str,b[1])),t=t,o=o)
                    # Two distinct offset digits on one real residual strip
                    # require width >= (quantum/4)/(p^o+2^t) > 1/p^o.
                    need(F(quantum//4,p**o+2**t)>F(1,p**o),'narrow-strip threshold impossible')
                    pairs+=1
        results.append(dict(multiplier=p,offset_quantum=quantum,adjacent_pairs=pairs,minimum=min_gap))
    n,_,_=periodic_numerator(4,(),(2,),8,p=3,sign=-1)
    need(n==0,'signed cycle destroys positive numerator premise')
    word=(3,3,2,2,2,3)
    end=replay(14743768,word,p=5)
    need(end==214550063188,'literal five-map control')
    for w,u,r in stammers(word):
        periodic_numerator(14743768,w,u,r,p=5)
    return dict(equal_slope=results,signed_zero=n,quinary_endpoint=end)
