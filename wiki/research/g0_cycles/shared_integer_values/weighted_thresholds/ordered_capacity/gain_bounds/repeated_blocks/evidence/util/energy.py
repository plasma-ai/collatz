"""Check every eligible three-ascent energy on the explicit rational diagnostic.

The only input is the explicit eight-block witness. Integer dip/height
bounds used below are recomputed by the same outward exact certificate.
No finite check here proves V or assumes rational cofactors are integers.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
from .blocks import requirements, certify_blocks
from .common import affine, need, actual_cycle, orbit

ASSETS=Path(__file__).resolve().parents[1]/'assets'


def one_runs(word):
    runs=[]
    i=0
    while i<len(word):
        if word[i]!=1:
            i+=1; continue
        j=i+1
        while j<len(word) and word[j]==1:
            j+=1
        runs.append((i,j))
        i=j
    return runs


def r3_checks(word, values, start, stop):
    runs=one_runs(word)
    out=[]
    for first,second,third in zip(runs,runs[1:],runs[2:]):
        i,j=first; k,l=second; s,z=third
        if not start<=i<stop or k!=j+1 or s!=l+1:
            continue
        # The final run is complete in all applications below. Testing
        # its full length controls every truncated final run as well.
        a,b,c=j-i,l-k,z-s
        e,f=word[j],word[l]
        need(e>=2 and f>=2,'two separating descent rows')
        v=(values[i]+1)/(1 << (a+1))
        d=b+c-2*a
        ratio=Q(3,2)**d/v**2
        vp=(3**(a+1)*v+(1 << (e-1))-1)/(1 << (b+e))
        tail=(3**(b+1)*vp+(1 << (f-1))-1)/(1 << (c+f))
        need(vp==(values[k]+1)/(1 << (b+1)),'one shared first descent cofactor')
        need(tail==(values[s]+1)/(1 << (c+1)),'literal last cofactor')
        need((values[z]+1)/2==3**c*tail,'last ascent endpoint')
        out.append(dict(start=i,end=z,a=a,b=b,c=c,e=e,f=f,d=d,
                        source=str(values[i]),v=str(v),vp=str(vp),w=str(tail),
                        ratio=str(ratio),
                        large_residue_ratio=str(16*v/(1 << (b+e+f))),
                        cofactor_energy=str(ratio**5*tail**3)))
    return out


def path_values(x, word):
    xs=[Q(x)]
    for e in word:
        xs.append((3*xs[-1]+1)/(1 << e))
    return xs


def check():
    obj=json.loads((ASSETS/'decorated_blocks.json').read_text())
    blocks=obj['blocks']; pars=obj['parameters']
    res=certify_blocks(blocks,pars['depth'],pars['J'],pars['h'],
                       requirements(blocks,pars['depth']))
    need(res is not None and res['margin']>0,'recomputed witness enclosure')
    lower=1543209887; upper=3086415121; Hupper=136016246232
    need(res['dips'][0]>lower and res['dips'][1]<upper
         and res['H'][1]<Hupper,'outward bounds used in this test')
    count=0; maxratio=Q(0); worst=None; maxspan=0
    minlarge=None; minterminal=None; maxenergy=Q(0)
    initial_count=0; maxinitial=Q(0)
    min_run_cofactor=None; run_cofactor_checks=0
    L=len(blocks[0])
    for typ,w in enumerate(blocks):
        need(w[-1]==blocks[0][-1],'common incoming boundary letter')
        # A full maximal run that starts in the current block sees only
        # this block and the next one: this is checked by the span bound.
        for nxt,vw in enumerate(blocks):
            ext=[w[-1]]+w+vw
            ext_runs=one_runs(ext)
            need(all(i+2<len(ext_runs) for i,(s,z) in enumerate(ext_runs) if 1<=s<L+1),
                 'every first-block run has two further runs in the finite extension')
            # Set phase1 to the common lower dip; invert the dummy edge.
            x0=Q((1 << w[-1])*lower-1,3)
            xs=path_values(x0,ext)
            for i,j in one_runs(ext):
                if not 1<=i<L+1:
                    continue
                cofactor=(xs[i]+1)/(1 << (j-i+1))
                need(cofactor>=1,'positive cofactor lower bound at every ascent run')
                min_run_cofactor=cofactor if min_run_cofactor is None else min(min_run_cofactor,cofactor)
                run_cofactor_checks+=1
            rows=r3_checks(ext,xs,1,L+1)
            for row in rows:
                need(row['end']<len(ext),'full final run before truncation')
                maxspan=max(maxspan,row['end']-row['start'])
                ratio=Q(row['ratio'])
                need(ratio<=1,'every complete three-ascent source inequality')
                large=Q(row['large_residue_ratio'])
                terminal=Q(row['w'])
                energy=Q(row['cofactor_energy'])
                minlarge=large if minlarge is None else min(minlarge,large)
                minterminal=terminal if minterminal is None else min(minterminal,terminal)
                maxenergy=max(maxenergy,energy)
                need(large>=1 and terminal>=1 and energy<=1,
                     'every triple is already in the large-source safe regime')
                c0=max(1,2*row['a']-row['b']+1)
                if c0<=row['c']:
                    r0=ratio/Q(3,2)**(row['c']-c0)
                    w0=terminal*(1 << (row['c']-c0))
                    j0=r0**5*w0**3
                    need(j0<=1,'stronger initial cofactor energy at the first relevant length')
                    initial_count+=1; maxinitial=max(maxinitial,j0)
                if ratio>maxratio:
                    maxratio=ratio; worst=dict(type=typ,next_type=nxt,**row)
                count+=1
    need((count,run_cofactor_checks,initial_count,maxspan)==(1600,2944,1040,63),
         'complete declared local-energy domains')
    need(maxratio==Q(497664,2197265659218750133225),'stated maximum source ratio')
    need(maxspan<L,'all needed windows fit in two consecutive blocks')
    need(minlarge>180 and min_run_cofactor>1539 and minterminal>1539,
         'exact printed lower margins')
    need(maxenergy<Q(1,10**47) and maxinitial<Q(1,10**48),
         'exact printed upper energy margins')
    need(Q(256,243)**62<Q(10**47),
         'every partial final run retains energy below one')
    # Starting later in the first ascent changes (a,v) to (a-1,3v)
    # and divides R3 by four; ending earlier in the last ascent decreases
    # R3 by powers of 3/2. Thus the finite tests cover all partial runs.
    peaks=[]
    for typ,w in enumerate(blocks):
        marker=L-39
        A,B,N=affine(w[:marker])
        gain=Q(A,B)
        need(gain**4>6**4*Hupper**9,'global gain exceeds 6 H^(9/4)')
        need(gain.numerator//gain.denominator==1794648509095950556139407870204879782,
             'stated homogeneous gain interval')
        need(3**8<2**13,'2 log2 3 -1 <9/4')
        peaks.append(dict(type=typ,prefix_length=marker,
                          ascent_runs=len(one_runs(w[:marker])),
                          gain=str(gain),gain_floor=gain.numerator//gain.denominator,
                          fourth_power_margin=str(gain**4/Q(6**4*Hupper**9))))
    ordinary=[]
    for seed in (27,31,703,9663,1410123943):
        xs,w=orbit(seed)
        rows=r3_checks(w,list(map(Q,xs)),0,len(w))
        need(all(Q(row['ratio'])<=1 for row in rows),'ordinary control R3 inequalities')
        ordinary.append(dict(seed=seed,checks=len(rows),
                             maximum=str(max((Q(row['ratio']) for row in rows),default=Q(0)))))
    offset_test=[]
    for q in (1,5):
        a,b,e,f=2,3,2,3
        P=3**(a+b+2); B=1 << (b+e+f)
        C=q*(3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e)))
        r=-C*pow(P,-1,B)%B; W=(P*r+C)//B
        ell=(W & -W).bit_length()-1
        rr=Q(3,2)**(b+ell-2*a)/(r*r)
        offset_test.append(dict(offset=q,r=r,W=W,ell=ell,ratio=str(rr)))
    need(offset_test[0]['ratio']=='9/168100' and offset_test[1]['ratio']=='3/2',
         'the source inequality distinguishes literal one from offset five')
    result=dict(scope='actual-source inequalities on the noninteger literal-unit diagnostic',
                checks=count,maximum=str(maxratio),worst=worst,max_span=maxspan,
                peaks=peaks,ordinary_controls=ordinary,
                minimum_large_residue_ratio=str(minlarge),minimum_terminal_cofactor=str(minterminal),
                maximum_terminal_energy=str(maxenergy),initial_energy_checks=initial_count,
                maximum_initial_energy=str(maxinitial),
                minimum_run_cofactor=str(min_run_cofactor),run_cofactor_checks=run_cofactor_checks,
                offset_test=offset_test,
                all_r3_inequalities=True,global_formal_height_gain_bound=False,
                shared_integer_occupancy=False)
    return result
