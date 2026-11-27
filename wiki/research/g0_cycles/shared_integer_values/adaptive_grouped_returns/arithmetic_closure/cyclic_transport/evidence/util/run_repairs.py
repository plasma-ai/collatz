"""Reproduce the supplemental first tests originally invoked from the shell.

Usage: python run_repairs.py even | signed-large
Outputs are disposable exact reports under evidence/output.
The main scripts in this folder reproduce their own named default tests.
"""
from shared import ROOT, OUT
from pathlib import Path
import itertools
import json
import sys
from coupled_exact import scan as pair_scan,segment_bits,bit_rho
from stationary_fast import scan as fold_scan
from three_signed import scan as triple_scan

HERE=Path(__file__).resolve().parent
BASE=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'


def sources():
    words=json.loads((BASE/'matched_paths/evidence/assets/words.json').read_text())
    other=json.loads((BASE/'evidence/assets/fixtures.json').read_text())
    return [('run_zeros_39',words['run_zeros_39']),
            ('coprime_contents_61',words['coprime_contents_61']),
            ('square_free_179',list(map(int,other['anchor_counterexample'])))]


def run(mode):
    data=sources()
    if mode=='signed-large':
        answer={name:pair_scan(name,w,coupled_only=False) for name,w in data}
        (OUT/'signed_large_fast.json').write_text(json.dumps(answer,indent=2))
        return
    if mode!='even':
        raise ValueError('mode must be even or signed-large')
    answer={name:pair_scan(name,w,first_only=(name=='square_free_179'),general_phases=True)
            for name,w in data}
    (OUT/'even_phase_repair.json').write_text(json.dumps(answer,indent=2))
    folds=[fold_scan(data[0][0],data[0][1],2,general_phases=True),
           fold_scan(data[0][0],data[0][1],3,general_phases=True),
           fold_scan(data[2][0],data[2][1],2,general_phases=True)]
    (OUT/'stationary_even_repair.json').write_text(json.dumps(folds,indent=2))
    count=0
    for length in range(1,13):
        for bits in itertools.product((0,1),repeat=length):
            if segment_bits(bit_rho(bits),sum(bits),length)!=list(bits):
                raise ArithmeticError('exact binary decoder regression')
            count+=1
    triple=triple_scan(data[0][1],general_phases=True)
    triple['binary_decoding_checks']=count
    (OUT/'three_even_repair.json').write_text(json.dumps(triple,indent=2))
    print('even-phase triple',triple['counts'],'binary cases',count,flush=True)


if __name__=='__main__':
    run(sys.argv[1])
