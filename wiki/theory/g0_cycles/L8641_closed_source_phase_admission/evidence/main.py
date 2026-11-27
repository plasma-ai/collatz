"""Replay the stated finite evidence of L8641; no independent tier."""
import subprocess
import sys
from pathlib import Path
from tools import Checker,evidence_parser

def main():
    args=evidence_parser(__doc__,quick=True).parse_args()
    wiki=Path(__file__).resolve().parents[4]
    driver=wiki/'research/g0_cycles/nonone_returns/source_ancestry/evidence/main.py'
    command=[sys.executable,'-O',str(driver),'--select','admission']
    if args.quick: command.append('--quick')
    run=subprocess.run(command,check=False)
    checker=Checker(quiet=True)
    checker.check('L8641 declared replay',run.returncode==0)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
