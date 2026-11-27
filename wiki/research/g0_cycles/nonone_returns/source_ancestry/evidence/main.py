"""Replay source ancestry, exact mixed packets, closure and auxiliary bounds.

From the repository root: uv run --no-sync python -O on this file.
The default includes every group and the guarded census through 2*10^10,
normally a few minutes with a C compiler supporting unsigned __int128.
--quick omits that census and explicitly does not verify the minimum floor.
All Python checks use integers or Fractions; C aborts on overflow or a cap.
Finite tests do not prove a uniform source-conditioned crossing bound.
"""
import json
import re
import subprocess
import sys
from pathlib import Path
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import closed_source_tests as core
import past_closure_repair as closure
import past_phase_cover as cover
import mixed_ancestry as mixed
import periodic_past_price as price
import window_exact as window

GROUPS=('admission','closure','pasts','packets','motifs','auxiliary','controls')

def auxiliary(quick):
    if quick:
        print('REDUCED: census omitted; the 2*10^10 minimum floor is not checked.')
    else:
        exe=core.OUT/'auxiliary_census'
        subprocess.run(['cc','-O3','-std=c11',str(HERE/'util/auxiliary_census.c'),'-o',str(exe)],check=True)
        run=subprocess.run([str(exe),'20000000000'],text=True,capture_output=True,check=True)
        (core.OUT/'auxiliary_census.txt').write_text(run.stdout)
        found=[(int(a),int(b),w) for a,b,w in re.findall(r'CYCLE min=(\d+) len=(\d+) word=(\d+)',run.stdout)]
        core.require(found==[(17,1,'1'),(65,4,'1113'),(73,4,'1122'),(85,2,'12'),(289,7,'1112114')],
                     'complete cycle list')
        core.require('DONE B=20000000000 cycles=5 certified_65_entrances=3' in run.stdout,'complete guarded census')
        print(run.stdout,end='')
    window.main()

def closure_checks():
    out=closure.closure()
    w,xs=closure.cycle((0,1,2,1,2))
    core.require(all(x.numerator%2 and x.denominator%2 for x in xs),'native rational odd points')
    core.require(all(w!=w[:q]*(len(w)//q) for q in range(1,len(w)) if len(w)%q==0),'primitive word')
    i,k=4,len(w)//2
    al=tuple(w[(i+j)%len(w)] for j in range(3))
    be=tuple(w[(i+k+j)%len(w)] for j in range(3))
    core.require((al,be)==((2,1,1),(1,1,2)),'expanding excursion words')
    core.require(xs[i]<xs[i+k] and xs[i+3]>xs[(i+k+3)%len(w)],'order reverses')
    core.require(2**sum(al)-3**len(al)==-11,'negative half-cycle denominator')
    out['expanding_fixture']=dict(labels='01212',word=''.join(map(str,w)),start=str(xs[0]))
    (core.OUT/'closure.json').write_text(json.dumps(out,indent=2)+'\n')

def main():
    parser=evidence_parser(__doc__,quick=True)
    parser.add_argument('--select',choices=GROUPS,action='append')
    args=parser.parse_args()
    sys.set_int_max_str_digits(0)
    checker=Checker()
    for group in args.select or GROUPS:
        print('Running '+group,flush=True)
        try:
            if group=='admission':
                core.main()
                cover.main()
            elif group=='closure':
                closure_checks()
            elif group=='pasts':
                data=[closure.long_past(r) for r in range(1,5)]
                (core.OUT/'pure_pasts.json').write_text(json.dumps(data,indent=2)+'\n')
                mixed.main()
            elif group=='packets':
                data=dict(families=price.fixed_families(),switch=price.switch_packet())
                (core.OUT/'packets.json').write_text(json.dumps(data,indent=2)+'\n')
            elif group=='motifs':
                data=dict(motifs=price.motif_tests(),forms=price.changing_forms())
                (core.OUT/'motifs.json').write_text(json.dumps(data,indent=2)+'\n')
                print(json.dumps(dict(checked=data['motifs']['checked'],**data['forms'])))
            elif group=='auxiliary':
                auxiliary(args.quick)
            else:
                driver=HERE.parents[1]/'fuel_packets/evidence/main.py'
                subprocess.run([sys.executable,'-O',str(driver),'--select','controls'],check=True)
            checker.check(group,True)
        except Exception as error:
            checker.check(group,False,str(error))
            return checker.finish()
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
