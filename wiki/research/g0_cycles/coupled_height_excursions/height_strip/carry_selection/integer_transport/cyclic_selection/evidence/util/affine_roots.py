"""Exact affine-root decoder and translated-root first tests.

The decoder tests a coefficient, not a sample of words.  The last exponent
does not occur in rho, and is recovered from the specified total.
"""
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path
import sys

from paths import OUT, ROOT, EV, ASSETS, half_sources
sys.path.insert(0,str(EV))
from util.model import profile, rho, compositions
from cycle_cells import need, cell


def decode(b,n,a):
    if not isinstance(b,int) or b<=0 or b%2==0 or a<n:
        return dict(word=None,reason='not a positive odd coefficient or total')
    prefix=[]; left=b; used=0
    for remaining in range(n,1,-1):
        delta=left-3**(remaining-1)
        if delta<=0:
            return dict(word=None,reason='nonpositive suffix',prefix=prefix,residual=left)
        e=(delta&-delta).bit_length()-1
        if e<1 or used+e+(remaining-1)>a:
            return dict(word=None,reason='positive-exponent budget',prefix=prefix,residual=left,proposed=e)
        prefix.append(e);used+=e;left=delta>>e
    if left!=1:
        return dict(word=None,reason='terminal coefficient',prefix=prefix,residual=left)
    word=prefix+[a-used]
    need(min(word)>=1 and sum(word)==a and rho(word)==b,'decoder witness')
    return dict(word=word,reason='literal coefficient')


def sources():
    native=json.loads((EV/'assets/modular_transport.json').read_text())['sources']
    names=('den11','den24917','den1753','forcing59','forcing2741','W1016','W2337','L1077',
           'forcing47','forcing2617','corridor233','projection233','closure2617')
    rows=[r for r in native if r['name'] in names]
    extra=json.loads((EV/'assets/transport_continuation.json').read_text())['empty_sources']
    rows += [dict(name='empty'+str(r['forcing']),f=r['forcing'],word=r['word'])
             for r in extra if r['forcing'] in (2483,6511)]
    rows += [dict(name='empty'+str(r['f']),f=r['f'],word=r['word'])
             for r in half_sources()]
    return rows


def main():
    # Independent small complete word languages, including coefficients absent
    # from each language.  This verifies uniqueness as well as successful parses.
    counts=[]
    for n,a in ((1,2),(2,4),(3,6),(4,5),(4,7),(5,8),(6,10)):
        lang={rho(w):list(w) for w in compositions(n,a)}
        for b in range(1,max(lang)+2):
            need(decode(b,n,a)['word']==lang.get(b),'complete decoder language agreement')
        counts.append(dict(n=n,a=a,word_count=len(lang),coefficient_bound=max(lang)))
    result={}
    for row in sources():
        p=profile(row['word']);f=row['f'];t=p['t'];a=p['a']
        need(len(set(p['x']))==2*t,'retained source is primitive')
        roots=[]
        for cut in range(2*t):
            w=p['w'][cut:]+p['w'][:cut]
            b=F(rho(w),p['M']); x=p['x'][cut]
            need(b==p['D']*x,'root has source fixed point')
            need((2**a+3**t)*b==rho(w),'affine squaring coefficient')
            need((b.denominator==1)==all(z.denominator==1 for z in p['U']),
                 'root integrality equivalent to full U')
            actual=f*b;need(actual.denominator==1,'actual-forcing root integer')
            if b.denominator==1:
                d=decode(int(b),t,a)
                need(d['word'] is None,'primitive source cannot have a literal half root')
            else:
                d=dict(word=None,reason='nonintegral root')
            # Translation x -> x+k changes the actual root coefficient by D*k;
            # this preserves its slope, but it no longer squares to the source.
            roots.append(dict(cut=cut,b=str(b),actual_b=int(actual),decode=d))
        result[row['name']]=dict(f=f,t=t,a=a,root_den=p['x'][0].denominator//
                    gcd(p['x'][0].denominator,p['D']),roots=roots)
        print(json.dumps(dict(name=row['name'],f=f,t=t,a=a,unit_root_den=F(rho(p['w']),p['M']).denominator,
                             first_failure=roots[0]['decode']['reason'])),flush=True)
    # Every already supplied strip target gives a translated physical root at
    # the same phase. This checks every coefficient and every inverse phase.
    composed=json.loads((OUT/'literal_composition.json').read_text())
    translated=[]
    for name,z in composed.items():
        p=profile(z['source_word']);f=z['f']
        for target in z['fixes']:
            q=target['q'];R=target['R'];v=[p['alpha'][i]+q[i+1]-q[i] for i in range(p['t'])]
            x=R[0]//2**q[0];source=int(f*p['x'][0]);k=x-source
            root=int(f*F(rho(p['w']),p['M'])); corrected=root+p['D']*k
            need(corrected==f*rho(v),'translated root numerator')
            need(corrected%f==0 and decode(corrected//f,p['t'],p['a'])['word']==v,
                 'translated root is an exact full word')
            need(k!=0,'literal target displaces source fixed point')
            translated.append(dict(name=name,physical_start=x,source_start=source,k=k,word=v))
    need(len(translated)==107,'all retained occupied target translations')
    # Arbitrary integer translations, with unrestricted height, are exhausted
    # by the exact minimum bound.  Only the two specified target cells are considered.
    empty=[]
    for n,a,f in ((25,40,251),(37,59,125)):
        z=cell(n,a,f);need(not z['cycles'],'unrestricted translated-root repair fails')
        empty.append({k:v for k,v in z.items() if k!='cycles'})
    # A nonprimitive square gives a genuinely literal root, so the obstruction
    # is source primitivity, rather than integer coefficients alone.
    need(decode(rho([2,2])//(4+3),1,2)['word']==[2],'ordinary fixed-point double control')
    (OUT/'affine_roots.json').write_text(json.dumps(dict(decoder_languages=counts,sources=result,
        translated_targets=translated,empty_translation_cells=empty),indent=2)+'\n')


if __name__=='__main__':main()
