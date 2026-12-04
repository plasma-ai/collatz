"""Rebuild mixed-word arithmetic and complete finite local certificates.

Default full run, no quick mode. Expected runtime: a few minutes. The
local prefix covers and bounded rigidity domain are proof-bearing. Varied
identity checks and native controls test only their stated finite domains.
No source theorem, ordinary integer coverage, RF or L526 is checked.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
OUTPUT=HERE/'output'
CHECKER=Checker()


def require(condition,message):
    if not CHECKER.check(message,bool(condition)):
        raise ArithmeticError(message)


def run(module,result_file=None,args=()):
    dest=OUTPUT/(module+'.log')
    if result_file:(OUTPUT/result_file).unlink(missing_ok=True)
    with dest.open('w') as stream:
        result=subprocess.run([sys.executable,'-O',str(HERE/'util'/(module+'.py')),*args],
                              cwd=OUTPUT,stdout=stream,stderr=subprocess.PIPE,
                              text=True,check=False)
    if result.returncode:print(result.stderr,file=sys.stderr)
    require(result.returncode==0,module+': explicit obligations pass under -O')
    return json.loads((OUTPUT/result_file).read_text()) if result_file else None


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    run('general_identities')
    rig=run('rigidity','rigidity.json')
    require(rig['shapes']==5450 and rig['finite_tuples']==45
            and rig['surviving_shapes']==[[1,1],[1,3],[2,2],[2,4],[3,3],[3,5],[4,4],[4,6]],
            'complete exact finite rigidity domain and eight shapes')
    relative=run('relative_cert','relative_cert.json')
    require(len(relative)==10 and all(not row['open'] for row in relative)
            and [row['max_sigma'] for row in relative]==[3,2,11,0,0,1,-2,-2,-2,-2],
            'every relative first-departure tree closes with its stated bound')
    r1=run('k1_search','k1_R1.json',('R1',))
    require(r1['targets']==26 and not r1['hits'],'complete 11/m2 short-exponent remainder')
    closed=run('closed_check','closed_check.json')
    require(all(not row['survivors'] for row in closed),'all closed-shape K1 comparisons are excluded')
    special=[row for row in closed if row['w']==[3] and row['m']==2]
    require(len(special)==1 and special[0]['hits']==15 and special[0]['comparisons']==21,
            'all upper-word presentations retained for the 15 initial 3/m2 hits')
    graph=run('r2_transducer','r2_transducer.json')
    require(graph['states']==114 and graph['edges']==116 and graph['frontier']==0,
            'complete resonant affine-state graph reconstructed')
    graphcheck=run('r2_graph_check','r2_graph_check.json')
    require(graphcheck['graph_complete'] and graphcheck['direct_cylinder_representatives']==187
            and graphcheck['control']['x']=='-43/27' and graphcheck['control']['y']=='-281/81',
            'graph closure, every path representative, and negative rational control')
    run('r2_finite_bound','r2_finite_bound.json')
    run('r2_gap_prune','r2_gap_prune.json')
    compact=run('r2_one_defect','r2_one_defect.json')
    require(compact['families']==525 and compact['finite_lengths']==2159
            and compact['ternary_possible']==0 and not compact['hits'],
            'complete compact-set zero/one-defect subfamily')
    resonant=run('resonant_certificate','r2_modular_certificate.json')
    require(resonant['direct_fourteen_letter_cylinders']==16256
            and resonant['early_defect_survivors']==0
            and sum(len(r['rejecting_leaves']) for r in resonant['local_prefix_cover'])==11,
            'resonant local lemma: eleven-leaf cover and every early-defect cylinder')
    require([r['residue_mod_256'] for r in resonant['auxiliary_residues']]==[221,53,205,165,189]
            and resonant['residue_extensions']==1280
            and resonant['exact_numerator_identities']==254
            and [r['word'] for r in resonant['native_controls']]==[[1,2],[1,1,1,2,1,1,4],[1,1,5],[1,3,3]],
            'five initial congruences, exact identities and all four native controls')
    return CHECKER.finish()


if __name__=='__main__':sys.exit(main())
