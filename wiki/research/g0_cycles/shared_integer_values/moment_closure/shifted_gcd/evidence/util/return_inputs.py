"""Read retained exact return inputs, including losslessly compressed JSON."""

import gzip
import json
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def load_asset(name):
    path = ASSETS / name
    payload = path.read_bytes()
    if path.suffix == '.gz':
        payload = gzip.decompress(payload)
    return json.loads(payload)
