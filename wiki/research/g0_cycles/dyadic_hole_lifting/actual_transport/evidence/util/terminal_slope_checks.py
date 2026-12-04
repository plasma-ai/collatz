"""Test the terminal-window replacement with all primitive coefficients retained."""
from pathlib import Path
from itertools import combinations, product
import random
import json
from transport_checks import literals, Source, Q, Z, need, form, gamma_pair, height, intercept

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)


def check(src,f,g,clusters):
    gam=gamma_pair(f,g)
    # Original supports, including labels canceled in the difference, are retained.
    all_labs=set(f['labels'])|set(g['labels'])
    cluster_sets=[set(c)&all_labs for c in clusters]
    if any(not c for c in cluster_sets):
        return None
    hs={i:height(src,i) for i in all_labs}
    need(all(max(hs[i] for i in a)<min(hs[i] for i in b)
             for a,b in zip(cluster_sets,cluster_sets[1:])), 'separated height ordering')
    mu=lambda i:src.mu(0,i)
    lam=[sum((gam.get(i,0)*mu(i) for i in c),Q(0)) for c in cluster_sets]
    total=sum(lam,Q(0))
    responses=[src.P*total+sum(lam[j+1:],Q(0))/3 for j in range(len(lam)-1)]
    need(3*responses[0]==(3*src.P+1)*total-lam[0], 'first response inversion')
    need(lam[-1]==3*(responses[-1]-src.P*total), 'last slope without after-support response')
    ref=min(cluster_sets[-1])
    L0=max(hs[i] for i in cluster_sets[0])-min(hs[i] for i in cluster_sets[0])
    Lt=max(hs[i] for i in cluster_sets[-1])-min(hs[i] for i in cluster_sets[-1])
    floor_bound=780*(Z(1)<<(L0+Lt))
    need(abs(lam[0])/mu(ref)<=floor_bound, 'lowest coefficient mass divided by top multiplier is local')
    B=max(abs(w)/mu(max(c)) for w,c in zip(responses,cluster_sets))
    need(abs(lam[-1])/mu(ref)<=48*B+floor_bound, 'terminal LS from internal responses only')
    # Full alphabet collision repaired by adding its missing multiplier.
    return dict(reduced=int(len(f['coeff'])==2 or len(g['coeff'])==2),
                fallback=int(len(set(hs[i] for i in f['labels']))==1 or
                             len(set(hs[i] for i in g['labels']))==1),
                last_at_closing=int(max(all_labs)==src.K-1),
                canceled=int(len(gam)<len(set(f['coeff'])|set(g['coeff']))))


def main():
    rng=random.Random(260428)
    report={}
    for name,src,windows in literals():
        lo=list(range(8)); mid=list(windows[1]); top=list(range(src.K-8,src.K))
        forms=[]
        # Every declared tuple is tested, but this is a finite identity test only.
        templates=[(lo,lo,top),(lo,top,top),(lo,mid,top),(lo,top), (top,top,top)]
        for t in templates:
            for _ in range(28):
                labs=sorted({rng.choice(a) for a in t})
                if len(labs)!=len(t):
                    continue
                f=form(src,labs)
                if f:
                    forms.append(f)
        cnt={k:0 for k in ('checks','reduced','fallback','last_at_closing','canceled')}
        for _ in range(180):
            f,g=rng.sample(forms,2)
            labels=set(f['labels'])|set(g['labels'])
            cl=[c for c in (lo,mid,top) if set(c)&labels]
            if len(cl)<2:
                continue
            row=check(src,f,g,cl)
            if row:
                cnt['checks']+=1
                for k in row:
                    cnt[k]+=row[k]
        report[name]=cnt
        print(name,cnt,flush=True)
    # A shared-prefix collision is compatible with an actual finite INTEGER path.
    q=(1,8,1); w=(2,3,1,3); word=q+w
    S=0; A=0
    for e in word:
        A=3*A+(1<<S); S+=e
    n=((1<<S)-A)*pow(3**len(word),-1,1<<(S+1))%(1<<(S+1))
    n=n or (1<<(S+1))
    xs=[n]
    for e in word:
        y=3*xs[-1]+1
        need((y&-y).bit_length()-1==e,'literal exact integer valuation')
        xs.append(y>>e)
    # Prefix p=(1) and q are both prefixes of this literal path.
    def image(v):
        b=Q(0)
        for e in v:b=(3*b+1)/2**e
        return b
    need(image((1,)+w)==image(q)==Q(527,1024),'shared-prefix inverse-constant collision')
    need(Q(3**5,2**10)!=Q(3**3,2**10),'complete slopes distinguish the collision')
    report['integer_prefix_collision']=dict(word=word,states=xs,
        first_prefix=[1],second_prefix=q,transport=w,zero_image='527/1024',
        complete_slopes=['243/1024','27/1024'],scope='finite path; no closed source or canonical amplitude match asserted')
    print('literal integer collision path',xs,flush=True)
    (HERE/'terminal_slope_checks_results.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':main()
