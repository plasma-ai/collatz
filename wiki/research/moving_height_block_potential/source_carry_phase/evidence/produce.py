"""Optional discovery replays; not a mathematical verification entry point.

From the repository root, use uv run --no-sync python followed by this path.
--kind census --height 26 regenerates one native census. Heights 3 through 34
have retained observations; large heights require dedicated machine time.
--kind independent repeats the changing-height particle diagnostic.
--kind thinning or --kind onset repeats the constant-factor diagnostics.
--kind merger replays the specified one-edge donor census at --height.
--kind deep replays the complete sources whose first descent is at least 11.
Outputs stay under ignored output/discovery/. No model result is a native
probability or a bound for Collatz trajectories.
"""
import argparse
import contextlib
from pathlib import Path
import runpy
import sys

HERE=Path(__file__).resolve().parent


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kind',choices=['census','merger','deep','independent','thinning','onset'],required=True)
    parser.add_argument('--height',type=int,default=26)
    args=parser.parse_args()
    out=HERE/'output/discovery'
    out.mkdir(parents=True,exist_ok=True)
    sys.path.insert(0,str(HERE/'util'))
    if args.kind in ('census','deep'):
        from native_census import replay_census
        row=replay_census(args.height,out,dump=11 if args.kind=='deep' else None)
        print({k:row[k] for k in ('h','dmax','argmax','capped')})
        return
    if args.kind=='merger':
        from native_census import replay_mergers
        row=replay_mergers(args.height,out)
        print({k:row[k] for k in ('h','N','M')})
        return
    if args.kind=='independent':
        module='independent_tail'
        argv=['20000','4','26,34,64,96,128,256,512,1024',str(out/'independent_tail.json')]
    elif args.kind=='thinning':
        module='thinning_model'
        argv=['0.7','3','40','1000']
    else:
        module='model_onset'
        argv=[]
    path=HERE/'util'/(module+'.py')
    sys.argv=[str(path),*argv]
    with (out/(module+'.txt')).open('w') as stream,contextlib.redirect_stdout(stream):
        runpy.run_path(str(path),run_name='__main__')
    print(f'diagnostic written under {out}')


if __name__=='__main__':
    main()
