"""Projection of recomputed data onto retained exact finite expectations."""
OMIT={'failures_actual_source','wrong','height_unrepaired','records','height_profiles',
      'trace_weights','amplitudes','gamma','ordinary_starts','source_values'}
def project(x):
    if isinstance(x,dict):return {k:project(v) for k,v in x.items() if k not in OMIT}
    if isinstance(x,list):return [project(v) for v in x]
    return x
