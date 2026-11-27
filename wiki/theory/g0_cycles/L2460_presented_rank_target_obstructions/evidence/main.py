"""Complete finite witnesses for L2460; default and quick have identical scope."""
from pathlib import Path
from runpy import run_path


def main():
    root=Path(__file__).resolve().parents[5]
    return run_path(str(root/'wiki/research/g0_cycles/integral_return_folding/evidence/source_targets.py'))['main']()


if __name__=='__main__':
    raise SystemExit(main())
