"""Optional capped or heuristic discovery; no negative mathematical verdict."""
import argparse,subprocess,sys
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument('mode',choices=('cover','beam'))
    args=parser.parse_args()
    name,argv=('guard_cover',['3347','8','18','30','--cap','500000']) if args.mode=='cover' else ('targeted_search',[])
    return subprocess.call([sys.executable,*(['-O'] if sys.flags.optimize else []),
                            str(Path(__file__).resolve().parent/'util'/(name+'.py')),*argv])

if __name__=='__main__':sys.exit(main())
