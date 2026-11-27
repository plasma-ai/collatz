"""Exact certificates for the ordered coalesced packing construction.

All verdicts use integer or rational arithmetic. The formal inverse profiles
for a general odd additive constant are explicitly distinguished from positive
integer inverse profiles; they can include negative preimages.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json


from .checks import need


def formal_heights(previous, additive=1):
    """Integer-residue inverse heights; no positivity filter for additive!=1."""
    old_q = len(previous)
    q = 3 * old_q
    result = []
    for r in range(q):
        h = previous[2*r % old_q]
        if (2*r-additive) % 3 == 0:
            h = max(h, 1 + previous[((2*r-additive)//3) % old_q])
        result.append(h)
    return result


def period_jump_measure(heights, n):
    """Rational jump measure on t/L in (0,1], with positive zero lift.

    The integer grid denominator is 3^(2n); the weight denominator is 3^n.
    """
    q = 3**n
    need(len(heights) == q, "period length")
    events = defaultdict(int)
    for r in range(1, q+1):
        h = heights[r % q]
        weight = 4**h * 3**(n-h)
        for j in range(3**h):
            events[(r+j*q) * 3**(n-h)] += weight
    return events


def pressure_constants():
    # beta=2^(7/3)<126/25, 4=beta^(6/7).
    need(126**3 > 128*25**3, "strict beta enclosure")
    # rho=3*(67/25)^(6/7)<7.
    need(3*201**6 < 7**7*25**6, "strict bulk pressure saving")
    # The same exponents provide a rational all-depth mass certificate:
    # P_n^7 *25^(6n) <= 3^(7n)*67^(6n).
    print(json.dumps({"pressure_constants": {
        "beta_upper": "126/25", "rho": "3*(67/25)^(6/7)",
        "rho_power7_over_7power7": str(Q(3*201**6, 7**7*25**6))}}), flush=True)


def full_phase_checks(max_n=7):
    profiles = {b: [0] for b in [1, -1, 13]}
    rows = []
    for n in range(1, max_n+1):
        q = 3**n
        for b in profiles:
            profiles[b] = formal_heights(profiles[b], b)
        hs = profiles[1]
        p = sum(4**h for h in hs)
        s = sum((Q(4, 3)**h for h in hs), Q(0))
        need(p**7 * 25**(6*n) <= 3**(7*n)*67**(6*n),
             ("Jensen bulk pressure", n, p))
        need(p <= Q(3,4)*7**n+Q(1,4)*3**n,
             ("collision floor bound", n, p))
        need(s <= Q(1,4)*Q(13,3)**n+Q(3,4)*3**n,
             ("fractional height moment", n))
        for b in [-1, 13]:
            # Formal inverse word congruences scale by the unit b.
            need(all(profiles[b][b*r % q] == hs[r] for r in range(q)),
                 ("formal residue conjugacy", n, b))
            need(Counter(profiles[b]) == Counter(hs), ("height distribution", n, b))
        events = period_jump_measure(hs, n)
        grid = q*q
        for b in [-1, 13]:
            transformed = defaultdict(int)
            for key, weight in events.items():
                transformed[(b*key-1) % grid + 1] += weight
            need(transformed == period_jump_measure(profiles[b], n),
                 ("complete jump measure dilation", n, b))
        # Exact source-phase expansion at all jumps and all intervening
        # midpoints for small n. Point values include the entire jump.
        tests = sorted(events)
        if n <= 4:
            tests = sorted(set(tests+[Q(a+b,2) for a,b in zip([0]+tests,tests)]))
        else:
            tests = tests[:40] + tests[-40:]
        for key in tests:
            t = Q(6**n*key, grid)
            direct = Q(0)
            boundary = Q(0)
            for r in range(1,q+1):
                h = hs[r % q]
                u = t*3**h / 6**n
                phase = u+1-Q(r,q)
                count = phase.numerator // phase.denominator
                direct += Q(4,3)**h * count
                boundary += Q(4,3)**h * (1-Q(r,q)-(phase-count))
            need(direct == Q(p,6**n)*t+boundary,
                 ("source phase identity", n, str(t)))
        # The all-phase absolute estimate provides only a large-t bound.
        bplus = sum((Q(4,3)**hs[r%q]*(1-Q(r,q)) for r in range(1,q+1)), Q(0))
        threshold = bplus / (Q(7,6)**n-Q(p,6**n))
        universal_threshold = Q(26**n+3*18**n,7**n-3**n)
        need(threshold <= universal_threshold, ("large-t safe region",n))
        rows.append({"n":n,"period_mass":p,"phase_upper":str(bplus),
                     "safe_t_from_actual_absolute_bound":str(threshold),
                     "universal_safe_t":str(universal_threshold)})
    print(json.dumps({"full_phase_checks": rows}), flush=True)


def scope_and_controls():
    # Any nontrivial positive shortcut 3x+1 cycle has minimum >=11:
    # directly verify the finite excluded sources before using that fact.
    for m in range(1,11):
        x=m
        seen=set()
        while x not in [1,2]:
            need(x not in seen, ("small-cycle exclusion",m,x))
            seen.add(x)
            x=(3*x+1)//2 if x%2 else x//2
    need(34**49 < 2**80 * 11**49, "cycle odd fraction >49/80")
    need(4**49 * 3**80 > 7**80, "49/80 exceeds packing cycle threshold")
    # Literal positive-source failure of paying each odd length increase
    # solely from that step's deadline increase.
    m=7; x=17; n=2; o=2
    need(x == ((3*((3*m+1)//2)+1)//2), "literal all-odd two-step source")
    need(Q(1,3)*Q(2**n,3**o) < Q(1,7)*Q(6,7)**n*Q(4,3)**o,
         "literal carry-only payment counterexample")
    # A whole family of positive cycles, with additive constant 1 modulo
    # every prescribed finite ternary conductor. Formal profiles at depths
    # <=k agree with +1, but positivity must not be dropped at small endpoints.
    base_num=3**8*4**5
    base_den=7**8
    need(base_num**36 > 3**5*base_den**36, "36-cycle failure for every conductor")
    rows=[]
    for k in range(1,5):
        d=3**(k-1); ell=8*d; o=5*d
        additive=2**ell-3**o
        start=3**o-2**o
        need(additive>0 and additive%3**k==1, ("additive phase agreement",k))
        x=start; odds=0
        for j in range(ell):
            odd=x%2
            need(odd==(j<o), ("literal positive cycle word",k,j))
            x=(3*x+additive)//2 if odd else x//2
            need(x>0, ("positive ordinary cycle",k,j))
            odds+=odd
        need(x==start and odds==o, ("cycle closure",k))
        need((3**ell*4**o)**36 > start*(7**ell)**36,
             ("single-atom packing failure",k))
        phase=[0];ordinary=[0]
        for _ in range(k):
            phase=formal_heights(phase,additive)
            ordinary=formal_heights(ordinary,1)
            need(phase==ordinary,("same finite formal phase",k))
        rows.append({"conductor_depth":k,"period":ell,"odd_count":o,
                     "additive":str(additive),"cycle_start":str(start),
                     "failure_horizon":36*ell})
    # Mandated minus control, retained at the same exponent.
    need(432**7>5*343**7, "minus cycle failure")
    print(json.dumps({"scope_and_controls":{
        "literal_carry_only_failure":{"m":7,"n":2,"endpoint":17,
            "deadline_increment":"4/27","job_length_increment":"64/343"},
        "packing_also_excludes_nontrivial_plus_cycles":True,
        "same_finite_formal_phase_positive_cycles":rows}}),flush=True)


def bit_pressure(max_n=12, cutoff=20000):
    # j=ceil(log_2 U) whenever U>1. For 3^h/2^n this is an exact
    # bit-length calculation. The candidate is eta>=j, not an estimate
    # involving rounded floating logarithms.
    previous=[0]
    retained={0:previous}
    worst=Q(0); witness=None
    window_worst=Q(0); window_witness=None; window_checks=0
    recurrence_checks=0; first_positive_defect=None
    rows=[]
    for n in range(1,max_n+1):
        old=previous
        previous=formal_heights(old)
        if n<=8: retained[n]=previous
        q=3**n
        first={}
        for r in range(1,q+1):
            h=previous[r%q]
            first.setdefault(h,r)
        positive=0
        windows=[]
        for h in range(n+1):
            power=3**h
            j=power.bit_length()-n if power>2**n else 0
            if j<=0: continue
            if h in first:
                positive+=1
                r=first[h]
                need(2**n*r>=j*power, ("full-period bit pressure",n,h,r,j))
                ratio=Q(j*power,2**n*r)
                if ratio>worst:
                    worst=ratio;witness=[n,h,r,j]
            windows.append((h,j,(j*power-1)//2**n))
        # Stronger, ordered initial-window pressure. Its strict bound rules
        # out any height >=h in the entire dangerous endpoint window.
        Rmax=max((R for _,_,R in windows),default=0)
        cumulative=[0]
        for R in range(1,Rmax+1):
            cumulative.append(cumulative[-1]+4**previous[R%q])
        for h,j,R in windows:
            need(cumulative[R]<4**h, ("ordered window pressure first test",n,h,j,R,cumulative[R]))
            ratio=Q(cumulative[R],4**h)
            if ratio>window_worst:
                window_worst=ratio;window_witness=[n,h,j,R]
            window_checks+=1
        # Exact two-child max identity, including the collision payment.
        oq=len(old); even_prefix=[0]; odd_prefix=[0]
        for y in range(1,2*Rmax+1):
            value=4**old[y%oq]
            even_prefix.append(even_prefix[-1]+(value if y%2==0 else 0))
            odd_prefix.append(odd_prefix[-1]+(value if y%2 else 0))
        loss=0
        for R in range(1,Rmax+1):
            if R%3==2:
                loss+=min(4**old[2*R%oq],4**(1+old[((2*R-1)//3)%oq]))
            S=(2*R-1)//3
            need(cumulative[R]==even_prefix[2*R]+4*odd_prefix[S]-loss,
                 ("two-child ordered max-pressure identity",n,R))
            W2=even_prefix[2*R]-odd_prefix[2*R]
            Ws=even_prefix[S]-odd_prefix[S]
            defect=Q(W2,2)-2*Ws-loss
            if first_positive_defect is None and defect>0:
                first_positive_defect=[n-1,R,str(defect)]
            recurrence_checks+=1
        rows.append({"n":n,"positive_height_levels":positive})
    # All real thresholds <=cutoff and every horizon: theta is increasing,
    # so a discarded original source never re-enters this band.
    p={m:0 for m in range(1,cutoff+1)}
    n=0; checked=0
    while p:
        p={x:h for x,h in p.items() if 2**n*x<=cutoff*3**h}
        if not p: break
        for x,h in p.items():
            power=3**h; j=power.bit_length()-n if power>2**n else 0
            if j>0:
                need(2**n*x>=j*power, ("finite-band bit pressure",n,x,h,j))
                checked+=1
        nxt={}
        for x,h in p.items():
            odd=x%2
            y=(3*x+1)//2 if odd else x//2
            nxt[y]=max(nxt.get(y,-1),h+odd)
        p=nxt;n+=1
        need(n<=1000,"finite test unexpectedly long")
    empty_horizon=n
    # No source above cutoff can violate through this entire horizon: its
    # realizer exceeds cutoff, whereas every possible bit cost is <=cutoff.
    lo,hi=0,2*cutoff+1
    while lo+1<hi:
        mid=(lo+hi)//2
        if (3**mid).bit_length()-mid<=cutoff: lo=mid
        else: hi=mid
    need((3**lo).bit_length()-lo<=cutoff,
         "automatic complementary source range")
    need((3**(lo+1)).bit_length()-(lo+1)>cutoff,
         "maximal horizon of the finite-band extension")
    all_source_horizon=lo
    # Literal suffix information through depth three does not make the
    # scalar bit-pressure cone invariant for arbitrary endpoint profiles.
    n0=8;x=7;h=6
    for k in range(1,4):
        need(h<=n0-k+retained[k][x%3**k], ("three-step suffix condition",k))
    j=(3**h).bit_length()-n0
    need(2**n0*x>=j*3**h, "fake atom starts in the bit cone")
    y=(3*x+1)//2
    jp=(3**(h+1)).bit_length()-(n0+1)
    need(2**(n0+1)*y<jp*3**(h+1), "fake atom leaves the bit cone")
    need(retained[n0][x%3**n0]<h, "fake atom is not a literal full prefix")
    controls=[]
    for multiplier,additive,start in [(3,-1,5),(5,1,7)]:
        x=start;h=0
        for n in range(201):
            power=multiplier**h;j=power.bit_length()-n if power>2**n else 0
            if j>0 and 2**n*x<j*power:
                controls.append({"multiplier":multiplier,"additive":additive,
                    "source":start,"n":n,"endpoint":x,"odd_count":h,
                    "theta":str(Q(2**n*x,power)),"bit_cost":j})
                break
            odd=x%2;x=(multiplier*x+additive)//2 if odd else x//2;h+=odd
        else:
            raise RuntimeError(("expected finite control witness absent",multiplier,additive))
    print(json.dumps({"bit_pressure_first_tests":{
        "full_period_depths":rows,"largest_bit_cost_over_theta":str(worst),
        "witness_n_h_r_bitcost":witness,"finite_band_cutoff":cutoff,
        "band_empty_at_horizon":empty_horizon,
        "all_positive_sources_all_horizons_through":all_source_horizon,
        "positive_coefficient_atoms_checked":checked,
        "ordered_window_first_tests":{"checks":window_checks,
            "max_V_over_4powerh":str(window_worst),"witness_n_h_j_R":window_witness,
            "two_child_identities_checked":recurrence_checks,
            "first_positive_ordered_defect_n_R_value":first_positive_defect},
        "generic_suffix_failure":{"n":n0,"x":7,"h":6,
            "actual_full_height":retained[8][7],"before_theta":"1792/729",
            "before_bit_cost":2,"after_theta":"5632/2187","after_bit_cost":3},
        "control_failures":controls}}),flush=True)


def few_even_layers():
    # With e<=2 even steps there are <=3 odd runs. The elementary run bound
    # gives n-e <=7 log_2(m+1). For n>=40 the integer inequalities below,
    # extended by n -> n+7, imply m>=n; hence eta>=m>=ceil(log_2 U).
    for n in range(40,47):
        need(2**(n-2)>=(n+1)**7, ("few-even analytic tail",n))
    words=0;worst=Q(0);witness=None
    for n in range(1,40):
        for e in range(min(2,n)+1):
            for even_positions in combinations(range(n),e):
                even=set(even_positions)
                B=0;h=0
                for j in range(n):
                    if j not in even:
                        B=3*B+2**j;h+=1
                power=3**h;mod=2**n
                source=(-B*pow(power,-1,mod))%mod
                if source==0: source=mod
                endpoint=(power*source+B)//mod
                # Check the original ordinary source, including every branch.
                x=source
                for j in range(n):
                    need((x%2==0)==(j in even), ("word realizes its claimed source",n,e,j))
                    x=(3*x+1)//2 if x%2 else x//2
                need(x==endpoint, "affine endpoint")
                cost=power.bit_length()-n if power>mod else 0
                need(mod*endpoint>=cost*power,
                     ("few-even finite part",n,e,even_positions,source))
                if cost:
                    ratio=Q(cost*power,mod*endpoint)
                    if ratio>worst:
                        worst=ratio;witness=[n,list(even_positions),source]
                words+=1
    print(json.dumps({"few_even_layers":{
        "standing":"exact all-horizon result for prefixes with at most two even steps",
        "finite_part_max_horizon":39,"parity_words_checked":words,
        "analytic_tail_starts":40,"max_finite_ratio":str(worst),"witness":witness}}),flush=True)


def cauchy_failure():
    # At z=1/100,n=22, the lower bounds for the *upper estimator* alone
    # exceed kappa^n/z. They diverge relative to it as n grows.
    # Conditions alpha<=1/4 and q*alpha>=8 are exact at both h=n,n-1.
    z=Q(1,100);n=22
    for h in [n,n-1]:
        alpha=z*Q(2**n,3**h)
        need(alpha<=Q(1,4) and 3**n*alpha>=8, ("Cauchy lower-bound range",h))
    all_odd_square=z/Q(16)*Q(96,49)**n
    after_all_odd_square=z/Q(128)*Q(96,49)**n
    need(all_odd_square>1 and after_all_odd_square>1,
         "phase-free estimators must fail the fair envelope")
    print(json.dumps({"cauchy_failure":{
        "n":n,"z":str(z),"whole_estimator_relative_square_lower":str(all_odd_square),
        "after_exact_all_odd_layer_relative_square_lower":str(after_all_odd_square)}}),flush=True)


def run():
    pressure_constants()
    scope_and_controls()
    full_phase_checks()
    cauchy_failure()
    bit_pressure()
    few_even_layers()
