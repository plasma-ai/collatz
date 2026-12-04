"""Clone-relative native helpers and a disposable output directory."""
from pathlib import Path
import os
import sys
HERE=Path(__file__).resolve().parent
OUT=Path(os.environ.get('SIGNED_SMOOTHING_OUTPUT',str(HERE.parent/'output'))).resolve()
OUT.mkdir(parents=True,exist_ok=True)
os.environ['NATIVE_TRANSPORT_OUTPUT']=str(OUT)
sys.path.insert(0,str(HERE.parents[2]/'evidence'/'util'))
WIKI=next(p for p in HERE.parents if p.name=='wiki')
sys.path.insert(0,str(WIKI/'theory/models_computation/moving_height_blocks/evidence/util'))
from common import need
