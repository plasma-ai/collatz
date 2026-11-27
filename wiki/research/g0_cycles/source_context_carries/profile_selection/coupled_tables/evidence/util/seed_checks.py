from pathlib import Path
from math import gcd
import json

def need(ok, label):
    if not ok:
        raise ValueError(label)

def trajectory(path, word, c, repeat):
    need(len(path)==len(word) and 0<=repeat<len(path), 'trajectory dimensions')
    for i,(x,e) in enumerate(zip(path,word)):
        y=path[i+1] if i+1<len(path) else path[repeat]
        need(x>0 and x%2 and e>=1 and y%2, 'native domain')
        need(3*x+c==(1<<e)*y, 'literal trajectory row')
    need(len(set(path))==len(path), 'first repetition')
    return min(path[repeat:]),len(path)-repeat,sum(word[repeat:])

def check_seeds():
    base=Path(__file__).resolve().parent.parent/'assets'
    r=json.loads((base/'seed_failure.json').read_text())
    e=r['source_word']; xx=r['source_states']; c=r['forcing']; m=min(xx)
    a=rho=0
    for ee in e:
        rho=3*rho+(1<<a); a+=ee
    D=(1<<a)-3**len(e); g=gcd(D,rho)
    need((c,xx[0])==(D//g,rho//g), 'unchanged native forcing')
    need(trajectory(xx,e,c,0)==(254120003,17,27), 'primitive source')
    need(m==xx[0] and m>33*c, 'minimum guard')
    q=m+c
    for p in (2,3):
        while q%p==0:
            q//=p
    need(q==r['q']==2024981, 'source divisor')
    need(r['seed']==m-2*(m+c)//q==r['path'][0], 'prescribed seed')
    need(trajectory(r['path'],r['word'],c,r['repeat_index'])==(437820623,17,27), 'larger terminal minimum')
    need(r['repeat_index']==914, 'first seed transient')
    repairs=json.loads((base/'seed_repairs.json').read_text())
    expected={2:(36818371,136,216,4245),4:(225319363,17,27,8)}
    for rr in repairs:
        k=rr['k']; lo,period,total=trajectory(rr['path'],rr['word'],c,rr['repeat_index'])
        need((lo,period,total,rr['repeat_index'])==expected[k], 'repair result')
        need(rr['path'][0]==m-2*k*(m+c)//q==rr['seed'], 'repair seed')
        need(lo<m and total<2*period, 'strict nonbase repair')
    need({r['k'] for r in repairs}=={2,4}, 'repair coverage')
    return {'source_minimum':m,'forcing':c,'failed_seed':r['seed'],'repairs':len(repairs)}

def check_controls():
    for mult,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x=start; seen=set()
        while x not in seen:
            need(x>0 and x%2==1 and len(seen)<100, 'control domain')
            seen.add(x); y=mult*x+c
            e=(y&-y).bit_length()-1
            need(e>=1, 'control odd row')
            x=y>>e
        need(x==start, 'literal control closure')
    return 4
