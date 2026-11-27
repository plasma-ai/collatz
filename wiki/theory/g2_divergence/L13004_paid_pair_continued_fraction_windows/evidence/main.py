"""Regenerate the exact continued-fraction window certificate.

From repository root: uv run --no-sync python -O and this path.
Default checks all3648385 native-power pairs through2405 bits, then all601
buckets, in about a minute. --quick checks6363 pairs through101 bits against
separate Python arithmetic and does NOT certify the large empty windows.
Requires a C compiler, pkg-config and GMP development files, plus the project
Python environment. Exact GMP integers and Python integers; no saved maxima
are inputs. Compilation and generated data stay in ignored output/.
"""
from contextlib import redirect_stdout
from pathlib import Path
import re
import runpy
import shlex
import shutil
import subprocess
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    try:
        cc=shutil.which('cc')
        if not cc:
            raise RuntimeError('C compiler required')
        flags=subprocess.run(['pkg-config','--cflags','--libs','gmp'],check=True,
                             capture_output=True,text=True).stdout
        exe=out/'cf_scan'
        subprocess.run([cc,'-O3',str(HERE/'util/cf_scan.c'),'-o',str(exe),
                        *shlex.split(flags)],check=True,capture_output=True,text=True)
        runs=[(101,'small.tsv',6363)]
        if not args.quick:
            runs.append((2405,'full.tsv',3648385))
        for bits,filename,wanted in runs:
            result=subprocess.run([str(exe),str(bits),str(out/filename)],check=True,
                                  capture_output=True,text=True)
            (out/f'scan_{bits}.txt').write_text(result.stderr)
            found=re.search(r'pairs=(\d+)',result.stderr)
            if found is None or int(found.group(1))!=wanted:
                raise ArithmeticError('incorrect native-power pair coverage')
        ns=runpy.run_path(str(HERE/'util/audit_certificate.py'))
        with (out/'checks.log').open('w') as log,redirect_stdout(log):
            if args.quick:
                ns['check_small']()
            else:
                ns['main']()
    except Exception as exc:
        checker.check('continued_fraction_certificate',False,str(exc))
    else:
        checker.check('continued_fraction_certificate',True,
                      'small comparison only; large windows skipped' if args.quick else
                      'all601 buckets and both exact empty windows')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
