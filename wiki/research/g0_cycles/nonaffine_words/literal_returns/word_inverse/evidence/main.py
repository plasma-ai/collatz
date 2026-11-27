"""Exact author evidence for word selection and weighted inverse returns.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/main.py

Default and --quick both run the full deterministic finite tests, expected
within several minutes. Arithmetic is exact integers and fractions. Inputs
are the retained source-rule table, return-chain witness and control words
embedded in the helpers. Dependencies are the standard library, tools.Checker
and evidence_parser, the adjacent literal_returns helpers, and their declared
positive_convolution helper. No private paths or cached success are inputs.
The finite tests do not prove ordinary target selection or universal density;
the latter has a separate written proof. All failures survive python -O.
"""
import json
from pathlib import Path
import subprocess
import sys
from fractions import Fraction as Q
from tools import Checker, evidence_parser


def main():
    evidence_parser('Check finite word constructors and weighted inverse range controls.').parse_args()
    root=Path(__file__).resolve().parent
    output=root/'output'
    output.mkdir(exist_ok=True)
    checks=Checker()
    commands=[('small_codes',),('first_tests','blocks'),('first_tests','hybrid'),
              ('first_tests','adaptive'),('source_selector',),('source_selector','--all-controls'),
              ('complete_prime_weights',),('verify_new',),('reverse_first',),('inverse_density',)]
    with (output/'checks.txt').open('w') as stream:
        for command in commands:
            result=subprocess.run([sys.executable,'-O',str(root/'util'/(command[0]+'.py')),*command[1:]],
                                  stdout=stream,stderr=subprocess.STDOUT,check=False)
            checks.check('fresh execution: '+' '.join(command),result.returncode==0)
            if result.returncode:
                print('Failure details:',output/'checks.txt')
                return checks.finish()
    load=lambda name:json.loads((output/(name+'.json')).read_text())
    weights=load('complete_prime_weights')
    checks.check('complete reduced prime family',weights['counts']=={
        'leaves_source_maximum':707394,'exceeds_K_visited_states':325873,
        'trivial_return':88642,'accepted':12084})
    checks.check('all seven five-cycles',sorted(max(r['canonical_numerators']) for r in weights['outputs'])
                 ==[557,653,665,761,797,905,1121])
    code=load('source_selector_all_controls')
    checks.check('first accepted width',code[-1]['width']==9 and code[-1]['free_windows']==19
                 and code[-1]['assignments']==524288 and len(code[-1]['accepted'])==1
                 and all(not r['accepted'] for r in code[:-1]))
    inverse=load('reverse_first')
    checks.check('first inverse depth',[(r['depth'],r['states'],r['matches']) for r in inverse['levels']]
                 ==[(0,15,0),(1,66,0),(2,237,0),(3,775,1)])
    checks.check('second-stage outputs',len(load('second_stage')['outputs'])==5)
    density=load('inverse_density')
    checks.check('all supplied inverse paths',len(density)==24)
    checks.check('finite residue scope',load('inverse_density_moduli')['checked_ordered_relations']==1446870)

    sys.path.insert(0,str(root/'util'))
    import first_tests as ft
    import weighted_returns as wr
    asset=json.loads((root/'assets/source_rule.json').read_text())
    table=asset['table']
    def apply(w):
        return tuple(table.get(''.join(str(w[(i+j)%len(w)]) for j in range(asset['width'])),w[i])
                     for i in range(len(w)))
    source_word=tuple(asset['source_word'])
    u=ft.bits(source_word)
    v=apply(u)
    checks.check('retained rule equals independently recomputed assignment',table==code[-1]['accepted'][0]['table'])
    checks.check('retained rule target',v==tuple(asset['target_word'])
                 and ft.primitive(v)==(1,1,1,1,1,0,0,0) and ft.point(v)==Q(211,13))
    controls=ft.KNOWN+[ft.bits(w) for name,w,m,d in ft.SOURCES if name!='prime186793_native']
    checks.check('pointwise fixed controls',all(apply(w)==w for w in controls))
    ordinary=load('ordinary_rule_counterexample')
    checks.check('ordinary counterexample',ordinary['image']=='4591/3' and ordinary['input']==169)
    # Read the retained chain as mathematical input and reconstruct every row.
    chain=json.loads((root/'assets/return_chain.json').read_text())
    word=tuple(chain['source_word'])
    X=ft.literal(word)
    first=chain['first']
    i,j=first['pair']
    q,c=3**first['h'],first['weight']
    seed=(c*X[i]+(q-c)*X[j])/q
    checks.check('retained relaxed seed',seed==Q(92857,117)==Q(first['seed']))
    current=seed
    values=[]
    for e in first['transient_word']:
        values.append(current)
        current,actual=wr.edge(current)
        checks.check('relaxed transient valuation',actual==e)
    Y=ft.literal(tuple(first['target_word']))
    checks.check('literal fifteen-cycle target',current==Y[0] and Y==tuple(map(Q,first['target'])))
    checks.check('actual eighteen states and original rank',len(set(values+list(Y)))==18
                 and len(set(Y))==15 and max(values+list(Y))<=max(X) and max(Y)<max(X))
    wr.inverse_check(seed,X,word,i,j,c,q,dict(transient_word=tuple(first['transient_word']),target=Y))
    middle=ft.literal(tuple(first['target_word']),3,13)
    second=chain['second']
    i,j=second['pair']
    c=second['weight']
    s=(c*middle[i]+(3-c)*middle[j])/3
    checks.check('retained second seed',s==515)
    why,result=wr.bounded_return(s,tuple(first['target_word']),middle,3,13)
    checks.check('second strict return',why=='accepted' and result is not None
                 and tuple(result['target'])==tuple(map(Q,second['target'])) and len(result['target'])==5)
    if result is not None:
        wr.inverse_check(s,middle,tuple(first['target_word']),i,j,c,3,result,3,13)
    return checks.finish()


if __name__=='__main__':
    raise SystemExit(main())
