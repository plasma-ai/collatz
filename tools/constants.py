"""Constants for ``tools``."""

#: claim lifecycle statuses
STATUSES = ('open', 'proved', 'refuted')
#: exceptional claim standings (the key is absent for normal standing)
STANDINGS = ('stale',)
#: recorded proof assumptions (the key is absent for a kernel-only proof)
ASSUMPTIONS = ('compiler',)
#: scrutiny tiers a claim can survive
TIERS = (0, 1, 2)
#: optional research organizing folders, never claim homes in theory
LADDER_DIRS = ('leads', 'routes', 'doors')

#: generated claim ledger filename, at the mathematics root
LEDGER_FILE = 'lemmas.md'
#: generated claim standing view filename, at the mathematics root
STANDING_FILE = 'standing.md'
#: mathematics wiki root directory name, at the repository root
MATH_DIR = 'wiki'
#: the conventions root, a sibling of the mathematics wiki at the repository root
DOCS_DIR = 'docs'
#: precise claims live in this child of the mathematics wiki
THEORY_DIR = 'theory'
#: the library of held sources, a sibling of the mathematics wiki at the repository root
LIBRARY_DIR = 'library'
#: whether a held third-party file must carry an open license term: the
#: library holds a paper's file only under an open license, and otherwise
#: the card cites the source (``False`` leaves the holding policy unenforced)
LIBRARY_OPEN_TERMS_ONLY = True
#: the depth of a card's folder below the library (1: ``library/<slug>/_index.md``)
LIBRARY_CARD_DEPTH = 1
#: wiki roots checked by the repository gate: the mathematics wiki, the
#: library and the conventions root docs/
WIKI_ROOTS = (MATH_DIR, LIBRARY_DIR, DOCS_DIR)
#: repository paths whose change is a tooling change, for which the light gate
#: battery keeps the repository tests: a folder ends in a slash, a file is named
#: whole
TOOLING_PATHS = (
    'tools/',
    'tests/',
    'scripts/',
    '.pre-commit-config.yaml',
    'pyproject.toml',
    'uv.lock',
)
#: lean corpus manifest path, relative to the repository root
LEAN_MANIFEST = 'lean/Manifest.json'
#: the tag vocabulary problem pages draw from: the library's subject shelves
#: (``library/<shelf>.md``), since this corpus follows no problem site
PROBLEM_TAGS: tuple[str, ...] | None = (
    'collatz',
    'collatz_analytic',
    'collatz_computation',
    'collatz_cycles',
    'collatz_real_dynamics',
    'collatz_stochastic_models',
    'collatz_surveys',
    'diophantine',
    'diophantine_linear_forms',
    'diophantine_rational_approximation',
    'diophantine_s_unit',
    'dynamics',
    'dynamics_iteration_theory',
    'dynamics_matrix_cocycles',
    'dynamics_padic',
    'dynamics_rigidity',
    'dynamics_symbolic',
    'group_theory',
    'number_theory',
    'number_theory_exponential_sums',
    'probability',
)

#: the lead page's required target fields (none here: a Collatz lead names no
#: problem number, so the route it records is its only target)
LEAD_TARGET_FIELDS: tuple[str, ...] = ()
#: the keys a lead page must not carry (the lead metadata replaces the status word)
LEAD_FORBIDDEN_KEYS = ('status',)
#: claim index filename inside every claim folder
CLAIM_INDEX = '_index.md'
#: claim folder name pattern (``L<id>_<slug>``)
CLAIM_DIR_PATTERN = r'^L(\d+)_[a-z0-9_]+$'
