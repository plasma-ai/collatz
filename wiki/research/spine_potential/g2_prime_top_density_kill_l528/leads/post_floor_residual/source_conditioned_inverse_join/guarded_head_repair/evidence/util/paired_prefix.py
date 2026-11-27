"""Try different incoming words on the adaptive cylinder, retaining guards."""
from fractions import Fraction as F
import json
import subprocess
from util.adaptive_packet import first_gain
from util.repair_checks import coeff, need, orbit



def main(executable):
    targets=(4075,6113,8449)
    data=json.loads(subprocess.check_output([str(executable),'8449',*map(str,targets)],text=True))
    maxima=[]
    for x in targets:
        hits=[r for r in data['hits'] if r['target']==x]
        best=max(hits,key=lambda r:F(3**r['o'],2**r['t']))
        xs,os,w=orbit(best['n'],best['t'])
        need(xs[-1]==x and os[-1]==best['o'],'maximizing witness replay')
        maxima.append(dict(endpoint=x,kappa=str(F(3**best['o'],2**best['t'])),word=w,**best))
    need(maxima[0]['kappa']==str(F(3**16,2**25)),'4075 all-length maximum')
    need(maxima[1]['kappa']==str(F(3**10,2**14)),'6113 all-length maximum')
    need(maxima[2]['kappa']=='1','8449 all-length prefix exclusion')
    originals=[first_gain(n, executable) for n in (3815,7911,12007)]
    need(originals[0]['first_gain']['t']==0,'reject already improving original source')
    need(originals[1]['first_gain']['t']==13,'tight source requires next endpoint')
    need(originals[2]['first_gain']['t']==16,'the next even parameter is not covered at 13')
    b=maxima[0]['word'];word='111011101100'
    need(coeff(word)==(12,8,8633),'incoming original word')
    need(orbit(1695,2)[0][-1]==3815,'original 3815 already has gain at time zero')
    repaired=[]
    for k in (0,1,3**15):
        j=3**9*k
        n=3815+4096*j;source=3175+2**26*k;x=6113+3**17*k
        ns,os,w=orbit(n,12);ys,ps,v=orbit(source,26)
        need(w==word and ns[-1]==x,'fixed original source and incoming word')
        need(v==b+'1' and ys[-1]==x,'different incoming prefix and whole conductor')
        need(0<source<n and F(3**17,2**26)/F(3**8,2**12)==F(3**9,2**14),'gain after unequal paired prefixes')
        need(n%9==8 and orbit((4*n-5)//9,2)[0][-1]==n,'entire calibration family was already excluded')
        repaired.append(dict(k=str(k),n=str(n),source=str(source),endpoint=str(x)))
    for k in (0,1,2**100):
        n=7911+8192*k
        ns,os,w=orbit(n,13)
        need(w==word+'0' and ns[-1]==6337+6561*k<n,'odd-parameter first descent cylinder')
        need(all(F(3**os[t],2**t)>=1 for t in range(13)),'no earlier value descent on that cylinder')
    return dict(maxima=maxima,census={k:v for k,v in data.items() if k!='hits'},
                originals=originals,paired_positive_calibration=repaired,
                exact_failed_transition=dict(n=7911,t=12,endpoint=12674,side=8449,
                                             required_prefix_clock='2187/2048',available_clock='1'))
