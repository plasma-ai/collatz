"""Exact repeat, window, and steepness checks for the decorated candidate.

The square-free check uses divide-and-conquer with exact Z arrays.
No hashing or probabilistic equality test is used.
"""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from .blocks import squarefree, requirements, certify_blocks, cert
from .common import affine, need

ASSETS=Path(__file__).resolve().parents[1]/'assets'


def zvalues(s):
    z=[0]*len(s)
    l=r=0
    for i in range(1,len(s)):
        if i<r:
            z[i]=min(r-i,z[i-l])
        while i+z[i]<len(s) and s[z[i]]==s[i+z[i]]:
            z[i]+=1
        if i+z[i]>r:
            l,r=i,i+z[i]
    return z


def find_square(s,base=0):
    n=len(s)
    if n<2:
        return None
    m=n//2
    left,right=s[:m],s[m:]
    zl=zvalues(left[::-1])
    zr=zvalues(right)
    zrl=zvalues(right+b'\xff'+s)
    zlr=zvalues(left[::-1]+b'\xff'+s[::-1])
    for p in range(1,n//2+1):
        if p<=m:
            l=zl[p] if p<m else 0
            r=zrl[len(right)+1+m-p]
            if l+r>=p:
                start=m-p-l
                need(s[start:start+p]==s[start+p:start+2*p],'exact left square')
                return base+start,p
        if p<=len(right):
            r=zr[p] if p<len(right) else 0
            l=zlr[m+1+n-m-p]
            if l+r>=p:
                start=m-l
                need(s[start:start+p]==s[start+p:start+2*p],'exact right square')
                return base+start,p
    del zl,zr,zrl,zlr
    return find_square(left,base) or find_square(right,base+m)


def check_z_algorithm():
    count=0
    for n in range(9):
        for data in product(range(3),repeat=n):
            s=bytes(data)
            brute=any(s[i:i+p]==s[i+p:i+2*p]
                      for p in range(1,n//2+1) for i in range(n-2*p+1))
            need((find_square(s) is not None)==brute,'square detector exhaustive comparison')
            count+=1
    return count


def local_repeats(word,start):
    """Every expanding tandem at every anchor, any base length and power."""
    xs=[start]
    for e in word:
        xs.append((3*xs[-1]+1)/(1 << e))
    count=0
    least=None
    arg=None
    for i in range(len(word)):
        A=B=1; C=0
        for p in range(1,(len(word)-i)//2+1):
            e=word[i+p-1]
            A*=3; C=3*C+B; B <<= e
            if A<=B or word[i:i+p]!=word[i+p:i+2*p]:
                continue
            j=2
            while i+(j+1)*p<=len(word) and word[i:i+p]==word[i+j*p:i+(j+1)*p]:
                j+=1
            charge=((A-B)*xs[i]+C)/(2*B**j)
            need((A-B)*xs[i+j*p]+C==Q(A,B)**j*((A-B)*xs[i]+C),
                 'repeated block shared-endpoint identity')
            need(charge>=1,'every local repeat has sufficient source size')
            if least is None or charge<least:
                least,arg=charge,dict(i=i,p=p,j=j,pi=word[i:i+p],source=str(xs[i]))
            count+=1
    return dict(count=count,least_charge=str(least),arg=arg,min_source=str(min(xs)))


def check():
    obj=json.loads((ASSETS/'decorated_blocks.json').read_text())
    blocks=obj['blocks']; pars=obj['parameters']
    J,h,t=pars['J'],pars['h'],pars['depth']
    L=len(blocks[0]); marker=L-39
    need((J,h,t,L)==(459513,113339,38,356),'stated finite construction parameters')
    for w in blocks:
        high=w[143:marker]
        need(len(high)==174 and high[:38]==high[68:106]==high[136:]==[1]*38,
             'three explicit 38-ascent separators')
        for code in (high[38:68],high[106:136]):
            need(len(code)==30 and code.count(1)==24 and code.count(2)==6,
                 'each retained decoration code has the stated composition')
    need(len(blocks)==8 and 0<h<J,'four decorations and binary mechanical slope')
    need(all(w[:143]==blocks[0][:143] and w[marker+1:]==blocks[0][marker+1:]
             for w in blocks),'common protected prefix and suffix')
    for c in range(4):
        u,v=blocks[2*c:2*c+2]
        need(u[:marker]+u[marker+1:]==v[:marker]+v[marker+1:]
             and v[marker]==u[marker]+1,'bit changes only the marked drop')
    need(all(sum(w)==sum(blocks[0])+i%2 for i,w in enumerate(blocks)),
         'all affine gains agree with the mechanical exponent count')
    need(all(len(w)==L and w[marker]>34 and max(w[:marker]+w[marker+1:])<=34
             for w in blocks),'unique marked drop in each block')
    midpoint=143+38+30+19
    # Whichever side of a cut contains the midpoint contains a complete
    # distinguishing code. The marker bit does not identify the decoration.
    left=[tuple(blocks[2*c][:midpoint]) for c in range(4)]
    right=[tuple(blocks[2*c][midpoint:marker]) for c in range(4)]
    need(len(set(left))==len(set(right))==4,'both sides distinguish all decorations')
    need(check_z_algorithm()==9841,'complete square algorithm comparison domain')
    labels=squarefree(J)
    need(labels[-1]==3 and 3 not in labels[:-1],'unique cyclic seam symbol')
    need(find_square(bytes(labels[:-1])) is None,'linear decoration word is square-free')
    # Any cyclic tandem touching the unique 3 would repeat it; every other
    # tandem lies in the checked linear interval. Thus labels are circularly
    # square-free (through one whole period).
    req=requirements(blocks,t)
    res=certify_blocks(blocks,t,J,h,req)
    need(res is not None and res['margin']>133085944,'all original literal windows and stated margin')
    need(136016246231<res['H'][0]<=res['H'][1]<136016246232,'stated height interval')
    need(1543209887<res['dips'][0]<=res['dips'][1]<3086415121,'stated dip interval')
    dip=res['dips'][0]
    need(dip>1410123943,'protected lower dip')
    local=[]
    for c in range(4):
        w=blocks[2*c]
        S=w[marker+1:]
        start=dip
        for e in reversed(S):
            start=((1 << e)*start-1)/3
        local.append(local_repeats(S+w[:marker],start))
    # A repeated substring containing a marked drop has base length a
    # multiple of L. Two copies then imply a square of decorations: a cut
    # on the left of the midpoint reads the suffix code, a cut on the right
    # reads the prefix code. Hence every repeated substring avoids markers
    # and lies in one of the four finite intervals just tested.
    Hlo,Hhi=res['H']; rholo,rhohi=res['rho']
    exposures=[]
    for c in range(4):
        w=blocks[2*c]
        stop=marker-t
        A,B,C=affine(w[:stop])
        y=(A*dip+C)/B
        need(w[stop:stop+t]==[1]*t,'full short outgoing window at high phase')
        ex=3*rholo*y*(1-1/Hlo)/((1 << (t+1))*3**t)
        need(ex>1,'every record is steep')
        exposures.append(ex)
    # A unique decoration forces primitive block period; the unique marker
    # positions force any exponent period to be a multiple of L. Literal
    # rational dynamics then gives a primitive cycle with distinct vertices.
    need(sum(v['count'] for v in local)==6659 and all(Q(v['least_charge'])>1539 for v in local),
         'all four finite repeat domains and stated charge margin')
    need(min(exposures)>2275653614,'stated all-record exposure margin')
    fixlo,fixhi=res['fixed']
    need(1543209887<fixlo<=fixhi<1543209888,'stated noninteger fixed point interval')
    need(cert.floorq(fixlo)==cert.floorq(fixhi) and fixlo>cert.floorq(fixlo),
         'the fixed point is nonintegral')
    # Shared injectivity still fails at the low dips: they have one source
    # class and lie below its second positive representative.
    r=cert.least(blocks[0][:t]); M=1 << (sum(blocks[0][:t])+1)
    global_lower=min(Q(x['min_source']) for x in local)
    need(global_lower>1543209887,'stated global positive source lower bound')
    # At any homogeneous record, y_i=u_i*y_record+beta_i with beta_i>=0.
    # Thus u_i*H+beta_i <= y_i*H/y_record <= dip_max*H/global_lower
    # at every low block boundary, uniformly over the choice of record.
    capacity_upper=res['dips'][1]*Hhi/global_lower
    need(r==1410123943 and M==18014398509481984
         and capacity_upper<272032082201<r+M,
         'stated allowed low intervals have a singleton class')
    report=dict(K=J*L,E=J*sum(blocks[0])+h,J=J,L=L,depth=t,
                fixed=[str(fixlo),str(fixhi)],height=[str(Hlo),str(Hhi)],
                dip_bounds=[str(x) for x in res['dips']],
                window_margin=str(res['margin']),
                exposure_lower=str(min(exposures)),local_repeats=local,
                source_class=r,source_modulus=M,global_source_lower=str(global_lower),
                low_capacity_upper=str(capacity_upper),
                all_repeat_bounds=True,all_literal_windows=True,all_records_steep=True,
                shared_injective_occupancy=False)
    return report
