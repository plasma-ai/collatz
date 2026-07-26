"""Constants for ``tools``."""

#: claim areas of the math corpus
AREAS = (
    'g0_cycles',
    'g1_tower',
    'g2_divergence',
    'wall',
    'models_computation',
    'spine_potential',
)
#: claim lifecycle statuses
STATUSES = ('open', 'proved', 'refuted')
#: scrutiny tiers a claim can survive
TIERS = (0, 1, 2)

#: generated claim ledger filename, at the math root
LEDGER_FILE = 'lemmas.md'
#: math wiki root directory name, at the repository root
MATH_DIR = 'math'
#: lean corpus manifest path, relative to the repository root
LEAN_MANIFEST = 'lean/Manifest.json'
#: claim index filename inside every claim folder
CLAIM_INDEX = '_index.md'
#: claim folder name pattern (``L<id>_<slug>``)
CLAIM_DIR_PATTERN = r'^L(\d+)_[a-z0-9_]+$'
