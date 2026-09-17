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
#: exceptional claim standings (the key is absent for normal standing)
STANDINGS = ('stale',)
#: scrutiny tiers a claim can survive
TIERS = (0, 1, 2)
#: optional research organizing folders, never claim homes in theory
LADDER_DIRS = ('leads', 'routes', 'doors')

#: generated claim ledger filename, at the math root
LEDGER_FILE = 'lemmas.md'
#: generated claim standing view filename, at the math root
STANDING_FILE = 'standing.md'
#: math wiki root directory name, at the repository root
MATH_DIR = 'collatz'
#: precise claims live in this child of the mathematics wiki
THEORY_DIR = 'theory'
#: wiki roots, including the optional Fractal reference manual
WIKI_ROOTS = (MATH_DIR, 'wiki', 'campaign/guides')
#: lean corpus manifest path, relative to the repository root
LEAN_MANIFEST = 'lean/Manifest.json'
#: claim index filename inside every claim folder
CLAIM_INDEX = '_index.md'
#: claim folder name pattern (``L<id>_<slug>``)
CLAIM_DIR_PATTERN = r'^L(\d+)_[a-z0-9_]+$'
