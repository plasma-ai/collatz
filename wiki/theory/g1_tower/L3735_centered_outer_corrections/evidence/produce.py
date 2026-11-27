"""Finite, exploratory full-energy fits with periodic-control directions.

Run with a sample count and optional growing or smoke mode.
The default 64-sample run normally takes several minutes below 1 GiB.
It uses NumPy and the standard library, prints JSON and writes no files.
Every diagnostic uses an explicit exception, including under python -O.
All time tails of the shifted outer factors are retained. No output is a
certified Haar integral or a conclusion about an infinite H1 source.
"""
from util.outer_fit import np, orbit, outer_factor, json, math, random, sys, require


def project(ref, directions):
    if not directions:
        return float(np.vdot(ref, ref).real)
    matrix = np.column_stack(directions)
    require(np.max(abs(matrix[0])) < 2e-11)
    uu, sig, _ = np.linalg.svd(matrix, full_matrices=False)
    threshold = max(1e-11, (sig[0] if len(sig) else 0)*1e-10)
    rank = sum(sig > threshold)
    residual = ref - uu[:, :rank] @ (uu[:, :rank].conj().T @ ref)
    result = float(np.vdot(residual, residual).real)
    require(result >= abs(ref[0])**2 - 1e-6)
    return result


def run(n, length, a, c, samples=64, kmax=6):
    xs = orbit(n, length, a, c)
    dilations = [2**(kmax-j)*a**j for j in range(kmax+1)]
    bits = max(32, (max(dilations)*sum(xs)).bit_length()+28)
    modulus = 1 << bits
    rng = random.Random(20261028+n+length+a+c)
    periods = list(range(1, 9))
    energies = []
    mass = []
    error = tail = 0.
    fftsize = 0
    for _ in range(samples):
        rr = rng.getrandbits(bits)
        factors = []
        for dil in dilations:
            coef = np.exp(2j*np.pi*np.array([((rr*dil*x) % modulus)/modulus for x in xs]))
            g, e, t, size = outer_factor(coef)
            factors.append(g)
            error, tail, fftsize = max(error, e), max(tail, t), max(fftsize, size)
        ref = np.pad(factors[0], (0, max(periods)))
        mixed = [np.pad(g, (0, max(periods)))-(g[0]/ref[0])*ref for g in factors[1:]]
        timed = [np.pad(factors[0], (p, max(periods)-p)) for p in periods]
        energies.append([project(ref, timed), project(ref, mixed),
                         project(ref, timed+mixed)] +
                        [float(np.vdot(ref-v, ref-v).real) for v in timed])
        mass.append(math.log(abs(ref[0])**2))
    ee, mm = np.array(energies), np.array(mass)
    print(json.dumps({"source": n, "N": length, "a": a, "c": c,
                      "samples": samples, "mixed_directions": kmax,
                      "periods": periods, "baseline": length+1,
                      "labels": ["time_only", "mixed_only", "combined"] +
                                ["period_"+str(p) for p in periods],
                      "mean_energies": list(ee.mean(axis=0)),
                      "geometric_energies": list(np.exp(np.log(ee).mean(axis=0))),
                      "log_energy_standard_errors": list(np.log(ee).std(axis=0, ddof=1)/math.sqrt(samples)),
                      "standard_errors": list(ee.std(axis=0, ddof=1)/math.sqrt(samples)),
                      "parameter_optimum_mean": float(np.exp(mm).mean()),
                      "exp_mean_mass": float(np.exp(mm.mean())),
                      "max_autocorrelation_error": error,
                      "max_discarded_factor_tail": tail, "max_fft_size": fftsize}), flush=True)


if __name__ == "__main__":
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    if len(sys.argv) > 2 and sys.argv[2] == "smoke":
        run(3, 2, 3, 1, samples)
        run(1, 12, 3, -1, samples)
        sys.exit(0)
    if len(sys.argv) > 2 and sys.argv[2] == "growing":
        for length, kmax in [(60, 4), (64, 4), (65, 4), (65, 8), (65, 16),
                             (200, 8), (200, 16)]:
            run(2**60-1, length, 3, 1, samples, kmax)
        sys.exit(0)
    for n, length, a, c in [(3, 2, 3, 1), (7, 5, 3, 1), (27, 69, 3, 1),
                           (27, 150, 3, 1), (27, 300, 3, 1),
                           (2**16-1, 23, 3, 1), (2**60-1, 65, 3, 1),
                           (2**60-1, 200, 3, 1), (1, 32, 3, -1),
                           (1, 80, 3, 1), (5, 81, 3, -1), (13, 84, 5, 1)]:
        run(n, length, a, c, samples)
