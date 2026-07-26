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
#: approach-ladder rung folders under a claim, in rung order
LADDER_DIRS = ('leads', 'routes', 'doors')
#: ladder entry statuses by rung folder (anatomy's exact vocabularies)
LADDER_STATUSES = {
    'leads': ('open', 'dead'),
    'routes': ('open', 'dead'),
    'doors': ('open', 'walled', 'dormant'),
}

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
