from fractions import Fraction as F
import json
from pathlib import Path

from core import need,numerator,row,source,strip

HERE = Path(__file__).resolve().parent.parent
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
ASSET=ROOT/Path('wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/assets/mod12_word.json')


def main():
    w=list(map(int,json.loads(ASSET.read_text())['word']))
    w[15517],w[15576]=w[15576],w[15517]
    c,xs,D,G=source(w)
    need((len(w),sum(w),G)==(15601,24727,1),'raw35 complete source')
    y,a,b=strip(xs[15569]-xs[15583])
    need((a,b)==(19,0),'raw35 paid quotient')
    need(F(3584966651,100000000)<F(y,c)<F(3584966652,100000000),'raw35 start')
    states=[y];es=[]
    for _ in range(11):
        y,e=row(y,c);states.append(y);es.append(e)
    need(es==[1,3,1,2,2,1,3,1,3,2,4],'raw35 exact excursion')
    need(all(x>c for x in states[:-1]) and 0<states[-1]<c,'raw35 first crossing')
    need(sum(es)==23 and numerator(es)==1860191,'raw35 prefix data')
    need(2**23*states[-1]==3**11*states[0]+1860191*c,'full affine excursion')
    err=states[8]-states[5]
    need(-185*c<100*err<-184*c,'same-source near return error')
    need(5*states[5]==31*c-32*err,'literal 131 closure defect')
    need(F(97880981,100000000)<F(states[-1],c)<F(97880982,100000000),
         'raw35 endpoint interval')
    out=dict(word=w,indices=[15569,15583],v2=a,v3=b,exponents=es,
             start_ratio_bounds=['35.84966651','35.84966652'],
             endpoint_ratio_bounds=['0.97880981','0.97880982'],
             near_return_error_ratio_bounds=['-1.85','-1.84'])
    return out
    print('raw35: full 15601-row seam; paid pair; eleven actual rows; first subunit crossing',flush=True)
