"""Exact first-collision targets and nearest-cylinder rounding."""
from fractions import Fraction as Q
from .common import EVIDENCE, m, need
from .inverse import complete
from . import recompute
import json

def build(word,N,mult,n):
    fw=[n];fs=[Q(1)]
    for e in word[:N]:
        x,rem=divmod(mult*fw[-1]+1,1<<e)
        need(rem==0 and x%2==1,'forward integer row')
        fw.append(x);fs.append(fs[-1]*Q(mult,1<<e))
    bw=[n];bs=[Q(1)]
    for e in word[N:][::-1]:
        x,rem=divmod((bw[-1]<<e)-1,mult)
        need(rem==0 and x%2==1,'backward integer row')
        bw.append(x);bs.append(bs[-1]*Q(1<<e,mult))
    return fw,fs,bw,bs

def inspect(word,N,mult,n,label):
    K=len(word);L=K-N
    fw,fs,bw,bs=build(word,N,mult,n)
    points=[('F',i,fw[i],fs[i]) for i in range(N+1)]
    points += [('B',j,bw[j],bs[j]) for j in range(1,L+1)]
    points.sort(key=lambda p:p[2])
    need(len(set(p[2] for p in points))==K+1,'no actual integer path collision')
    lo=hi=None;lowpair=highpair=None
    for a,b in zip(points,points[1:]):
        delta=b[3]-a[3]
        if delta==0:continue
        root=Q(a[2]-b[2])/delta
        if root<0 and (lo is None or root>lo):lo,lowpair=root,[a[:2],b[:2]]
        if root>0 and (hi is None or root<hi):hi,highpair=root,[a[:2],b[:2]]
    rho=fs[-1]/bs[-1]
    need(rho<1,'contracting join')
    displacement=Q(fw[-1]-bw[-1])/(bs[-1]-fs[-1])
    first=displacement in (lo,hi)
    d=m.prepare(word,mult,1)
    need(d['rotation']==0,'chosen origin is a record')
    y0=Q(d['numerators'][0],d['denominator'])
    need(y0-n==displacement,'collision fixed point')
    H=Q(d['height_num'],d['height_den']);depth=d['budget']-1
    target=fw[:N]+bw[:0:-1]
    need(len(target)==K,'one-seam target')
    order=d['order']
    target_order=all(target[order[j+1]]>target[order[j]] for j in range(K-1))
    free={j%K for j in range(N-depth+1,N+depth)}
    window_fit=depth<=min(N,L)
    radius=[0]*K;chosen=target[:];margin_pass=True;gap_pass=True
    margins=[];gap_ratios=[];outside=[]
    for i in range(K):
        a,b,s=d['rows'][i]
        low=Q(a+b,1<<s);high=Q(a,1<<s)*H+Q(b,1<<s)
        cell=m.cylinder(d,i,depth,depth);r,M=cell['residue'],cell['modulus']
        if i not in free:
            need((target[i]-r)%M==0,'literal anchor cylinder')
            if not low<=target[i]<high:outside.append(i)
        else:
            radius[i]=M//2
            if not (target[i]-low>=radius[i] and high-target[i]>radius[i]):margin_pass=False
            margins.append(min(Q(target[i])-low,high-target[i])/radius[i])
            delta=(r-target[i])%M
            if delta>M//2:delta-=M
            chosen[i]+=delta
            need(abs(delta)<=radius[i],'nearest rounding bound')
        need((chosen[i]-r)%M==0,'chosen cylinder')
    rank_failures=[]
    for i,j in zip(order,order[1:]):
        if target[j]-target[i]<radius[i]+radius[j]+2:
            gap_pass=False
            rank_failures.append(dict(left_phase=i,right_phase=j,left_target=target[i],
                                      right_target=target[j],left_radius=radius[i],
                                      right_radius=radius[j]))
        if radius[i]+radius[j]:gap_ratios.append(Q(target[j]-target[i]-2,radius[i]+radius[j]))
    feasible=not outside
    for i in range(K):
        cell=m.cylinder(d,i,depth,depth)
        feasible &= cell['lower']<=chosen[i]<=cell['upper']
    feasible &= all(chosen[order[j+1]]-chosen[order[j]]>=2 for j in range(K-1))
    if first and window_fit and target_order and margin_pass and gap_pass and not outside:
        need(feasible,'proved rounding criterion')
    out=dict(label=label,multiplier=mult,seed=n,N=N,L=L,K=K,E=sum(word),B=d['budget'],
             first_collision=first,displacement=str(displacement),
             window_fit=window_fit,
             displacement_approx=float(displacement),lower_pair=lowpair,upper_pair=highpair,
             target_order=target_order,interval_clearance=margin_pass,rank_clearance=gap_pass,
             outside_anchors=outside,nearest_feasible=bool(feasible),
             minimum_interval_ratio=str(min(margins)) if margins else None,
             minimum_gap_ratio=str(min(gap_ratios)) if gap_ratios else None,
             nonliteral=sum((1<<word[i])*chosen[(i+1)%K]-mult*chosen[i]-1!=0 for i in range(K)))
    if feasible:
        out['word']=word;out['assignment']=chosen
    if rank_failures:
        out['lowest_rank_clearance_failure']=min(rank_failures,
                                                key=lambda r:max(r['left_target'],r['right_target']))
    if not feasible:
        scan=m.scan(d,depth,depth)
        out['full_ordered_feasible']=scan['feasible']
        if not scan['feasible']:
            out['full_ordered_failure']=scan['failure']
            out['failed_cylinder']=m.cylinder(d,scan['failure']['phase'],depth,depth)
    return out


def literal_word(mult, seed, N, L, terminal=None):
    forward, backward = [], []
    value = seed
    for _ in range(N):
        raw = mult*value+1
        e = (raw & -raw).bit_length()-1
        forward.append(e)
        value = raw >> e
    value = seed
    amin, maximum = (2,5) if mult == 3 else (3,10)
    for _ in range(L-(2 if terminal else 0)):
        for e in range(amin,maximum+1):
            raw = (value << e)-1
            if raw % mult == 0 and (raw//mult) % mult:
                break
        else:
            raise ValueError('bounded canonical inverse branch')
        backward.append(e)
        value = raw//mult
    if terminal:
        e,f,_,_ = complete(value,sum(terminal),mult)
        need([e,f] == terminal, 'prescribed inverse completion recipe')
        backward += [e,f]
    return forward+backward[::-1]


def block_fill(word,N):
    data = m.prepare(word,5,1)
    K,t = len(word),data['budget']-1
    fw,_,bw,_ = build(word,N,5,7)
    target = fw[:N]+bw[:0:-1]
    free = set(range(N-t+1,N+t))
    anchors = {i:target[i] for i in range(K) if i not in free}
    pending,blocks,left = [],[],None
    for i in data['order']+[None]:
        if i is not None and i in free:
            pending.append(i)
            continue
        if pending:
            cells = [m.cylinder(data,j,t,t) for j in pending]
            low = max([c['lower'] for c in cells]+([] if left is None else [anchors[left]+2]))
            high = min([c['upper'] for c in cells]+([] if i is None else [anchors[i]-2]))
            cost = sum(c['modulus'] for c in cells)+2*(len(cells)-1)
            need(high-low > (1 << 200)*cost, 'common-interval rank-block capacity')
            blocks.append(pending)
            pending = []
        left = i
    need(len(blocks) == 18 and sum(map(len,blocks)) == 25, 'complete seam block partition')
    chosen,previous = [0]*K,None
    for i in data['order']:
        cell = m.cylinder(data,i,t,t)
        low = max(cell['lower'],1 if previous is None else previous+2)
        r,M = cell['residue'],cell['modulus']
        least = r+M*((low-r+M-1)//M)
        value = anchors[i] if i in anchors else least
        need(least <= value <= cell['upper'] and (value-r) % M == 0, 'anchored greedy fill')
        chosen[i],previous = value,value
    support = [i for i in range(K) if (1 << word[i])*chosen[(i+1) % K]-5*chosen[i]-1]
    need(support == list(range(1127,1153)), 'anchored greedy has twenty-six seam defects')


def shadow_checks():
    specs = json.loads((EVIDENCE/'assets/constructions.json').read_text())['shadows']
    need(len(specs) == 2, 'two explicit constructions')
    records,data_rows = [],[]
    for spec in specs:
        w = literal_word(5,7,spec['N'],spec['L'],spec['inverse_terminal'])
        rec = inspect(w,spec['N'],5,7,spec['label'])
        need(rec['nearest_feasible'] and rec['first_collision'] and rec['window_fit'],
             'full-depth first-collision construction succeeds')
        need(rec['interval_clearance'] and rec['rank_clearance'], 'quantitative rounding hypotheses')
        interval_power,rank_power = (204,200) if spec['N'] == 1140 else (190,186)
        need(Q(rec['minimum_interval_ratio']) > 1 << interval_power and
             Q(rec['minimum_gap_ratio']) > 1 << rank_power, 'displayed exact margin powers')
        need(rec['nonliteral'] == spec['nonliteral'], 'stated seam defect count')
        summary,data = recompute.verify(rec)
        need(summary['q_bits'] == spec['denominator_bits'], 'noninteger denominator size')
        records.append(rec)
        data_rows.append(data)
    stability = recompute.stability(*data_rows)
    need(Q(stability['shift_bound']) < Q(2)**-324 and
         abs(Q(stability['shift'])) < Q(2)**-328 and
         Q(stability['chamber_margin']) > Q(1,8), 'displayed exact stability powers')
    recompute.early_counterexample(data_rows[0])
    recompute.controls()
    block_fill(records[0]['word'],1140)


def failed_first_collisions():
    early = inspect(literal_word(5,7,232,13),232,5,7,'early_join')
    need(early['first_collision'] and early['target_order'] and early['window_fit'],
         'early multiplier-five terminal collision satisfies geometry')
    need(not early['full_ordered_feasible'] and early['failed_cylinder']['count'] == 0,
         'first collision does not imply nonempty cylinders')
    for N,L,K,E,B,first,window in [(30,9,39,62,9,False,True),
                                   (27,7,34,54,10,True,False),
                                   (12,5,17,27,10,True,False)]:
        rec = inspect(literal_word(3,31,N,L),N,3,31,'ordinary_join')
        need((rec['K'],rec['E'],rec['B']) == (K,E,B), 'ordinary calibration budgets')
        need(rec['first_collision'] == first and rec['window_fit'] == window,
             'exact ordinary geometry and depth outcome')
        need(not rec['nearest_feasible'] and not rec['full_ordered_feasible'],
             'ordinary finite calibration rejects')
        if first:
            need(rec['target_order'], 'trimming repairs target rank order')


def inverse_budget_checks():
    counts = []
    for mult,cap in [(3,10),(5,28)]:
        count = divisible = 0
        for x in range(1,1000,2):
            if x % mult == 0:
                continue
            for total in range(cap,cap+65):
                e,f,z,b = complete(x,total,mult)
                need(e+f == total and (x << e) == mult*z+1 and (z << f) == mult*b+1,
                     'inverse completion exact rows')
                count += 1
                divisible += b % mult == 0
        counts.append((count,divisible))
    need(counts == [(21645,7217),(26000,5200)], 'complete declared inverse-test domains')
    need(complete(1,11,3) == (4,7,5,213), 'terminal extendibility is not asserted')


def budget_coupling_checks():
    results = []
    for mult,n,N in [(3,31,30),(5,7,1140)]:
        amin,cap = (2,10) if mult == 3 else (3,28)
        forward = literal_word(mult,n,N,0)
        canonical = literal_word(mult,n,0,200)[::-1]
        values,sums = [n],[0]
        for e in canonical:
            values.append(((values[-1] << e)-1)//mult)
            sums.append(sums[-1]+e)
        completed = fit = near = first = feasible = 0
        candidates = []
        for L in range(2,201):
            K = N+L
            E = (mult**K).bit_length()
            remaining = E-sum(forward)-sums[L-2]
            if remaining < cap:
                continue
            e,f,_,b = complete(values[L-2],remaining,mult)
            completed += 1
            rho = Q(mult**K,1 << E)
            if rho <= Q(mult,1 << amin):
                continue
            H = Q(K,mult)/(1-rho)
            B = 2
            while 1 << (B-2) < H:
                B += 1
            if B-1 > min(N,L) or not 1 < n < H:
                continue
            fit += 1
            gamma = Q(mult**L,1 << (E-sum(forward)))
            endpoint = n
            for ex in forward:
                endpoint = (mult*endpoint+1) >> ex
            displacement = gamma*(endpoint-b)/(1-rho)
            if not -1 < displacement < 1:
                continue
            near += 1
            word = forward+(canonical[:L-2]+[e,f])[::-1]
            rec = inspect(word,N,mult,n,'completed_budget')
            first += rec['first_collision']
            feasible += rec['nearest_feasible']
            candidates.append((L,e,f))
        results.append((completed,fit,near,first,feasible,candidates))
    need(results == [(2,0,0,0,0,[]),
                     (92,56,2,0,0,[(40,17,190),(71,17,87)])],
         'minimal-total coupling finite failure domain')
