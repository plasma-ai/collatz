"""Replay the repaired-L620 review from its exact subject as of 2026-09-12.

This filing wrapper reads the nine frozen mathematical inputs from the copy
retained under ``evidence/assets/`` and runs the frozen keeper, its negative
controls, and the frozen author programs/controls. It does not grade the
report. Default runtime is about two minutes.
--extract requires a new output directory.
"""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


HERE=Path(__file__).resolve().parent
# The retained pages carry a .txt suffix so that they are not read as live wiki pages.
# The keys name the retained copy's own layout of 2026-09-12 under assets/, as
# received: a later move of the live tree does not move the frozen subject.
ASSETS=HERE.parent.parent/'assets'
CLAIM='frozen_subject/collatz/theory/g0_cycles/L620_corner_crossing_survival_density'
SUBJECT=[
    'frozen_subject/collatz/theory/g0_cycles/L2_cycle_equation_admissibility/_index.md',
    'frozen_subject/collatz/theory/g0_cycles/L2_cycle_equation_admissibility/_proof.md',
    'frozen_subject/collatz/theory/g0_cycles/L369_corner_slice_2e58/_index.md',
    'frozen_subject/collatz/theory/g0_cycles/L369_corner_slice_2e58/_proof.md',
    CLAIM+'/_index.md',
    CLAIM+'/_proof.md',
    CLAIM+'/evidence/bracket_check.py',
    CLAIM+'/evidence/main.py',
    CLAIM+'/evidence/sigma3_exact.py',
]


def require(condition,message):
    if not condition:
        raise ValueError(message)


def frozen_subject():
    result={}
    for name in SUBJECT:
        path=ASSETS/(name+'.txt' if name.endswith('.md') else name)
        require(path.is_file(),'frozen subject is not complete: '+name)
        result[name]=path.read_bytes()
    print('PASS nine frozen mathematical inputs read from the retained copy of 2026-09-12')
    return result


def extract(files,target):
    for name,data in files.items():
        path=target/'subject'/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)


def replay(target):
    author=target/'subject'/CLAIM/'evidence'
    jobs=[
        (HERE/'keepers/v3_keeper.py',[],0,'V3 KEEPER RESULT: ALL LEGS PASSED'),
        (HERE/'keepers/v3_keeper.py',['--negative'],0,'NEGATIVE RESULT: ALL MUTATIONS FLIPPED'),
        (author/'main.py',[],0,'ALL CHECKS PASSED'),
        (author/'sigma3_exact.py',[],0,'RESULT: ALL CHECKS PASSED'),
        (author/'sigma3_exact.py',['--mutate'],1,'ANCHOR-sigma1'),
        (author/'bracket_check.py',[],0,'RESULT: PASS (20/20 checks)'),
        (author/'bracket_check.py',['--control','skip-survivor'],1,'CONTROL_FLIPPED'),
        (author/'bracket_check.py',['--control','unsafe-width'],1,'CONTROL_FLIPPED'),
    ]
    for script,flags,expected,marker in jobs:
        result=subprocess.run([sys.executable,'-I','-S',str(script),*flags],cwd=target,capture_output=True,text=True)
        print(result.stdout,end='')
        if result.stderr:
            print(result.stderr,end='',file=sys.stderr)
        require(result.returncode==expected and marker in result.stdout,'frozen replay outcome differs: '+script.name+' '+str(flags))
    print('PASS all eight fresh frozen evidence and control invocations; no grading asserted')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extract',type=Path)
    args=parser.parse_args()
    files=frozen_subject()
    if args.extract:
        args.extract.mkdir(parents=True,exist_ok=False)
        extract(files,args.extract)
        print('Extracted the frozen subject to',args.extract)
    with tempfile.TemporaryDirectory(prefix='l620_repaired_replay_') as temporary:
        target=Path(temporary)
        extract(files,target)
        replay(target)


if __name__=='__main__':
    main()
