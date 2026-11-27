"""Exact primitive evaluation kernel and its coefficient-norm covering bound."""

from __future__ import annotations

from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import require
from util.covolume_dual import build, logq
from util.joint_module import coefficient_module, emit, row_lattice


def run(h, a, D):
    low = coefficient_module(h, a, D - 1)
    high = coefficient_module(h, a, D)
    LL = low['IC']
    HH = high['IC']
    rank = LL.nrows()
    n = HH.nrows()
    T = fmpz_mat(60 * D, 60 * (D + 1))
    for s in range(3):
        for k in range(D):
            for e in range(20):
                i = 20 * (s * D + k) + e
                T[i, 20 * (s * (D + 1) + k) + e] = -a
                T[i, 20 * (s * (D + 1) + k + 1) + e] = 2
    kernel = LL * fmpq_mat(T)
    params = fmpq_mat([[kernel[i, j] for j in high['pcols']] for i in range(rank)])
    K = params * high['V'].inv()
    require(
        all(x.q == 1 for x in K.entries()),
        'primitive polynomial product belongs to the full degree-D module',
    )
    require(kernel == K * HH, 'exact polynomial kernel coordinate reconstruction')
    require(
        K * high['V'] * high['EV'] == fmpq_mat(rank, 60),
        'all product rows evaluate to zero',
    )
    require(rank == n - 60, 'evaluation kernel has the expected rational rank')
    emit('kernel_primitivity_start', rank=rank)
    KH = row_lattice(K.transpose())
    require(
        abs(KH.det()) == 1,
        'product kernel is primitive in the complete integral coefficient module',
    )
    Z = fmpz_mat(
        [[int(kernel[i, j]) for j in range(kernel.ncols())] for i in range(rank)]
    )
    emit('kernel_coefficient_reduction_start', rank=rank)
    ZR, U = Z.lll(transform=True)
    require(
        U * Z == ZR and abs(U.det()) == 1,
        'exact unimodular polynomial-kernel reduction',
    )
    G = ZR * ZR.transpose()
    maxsq = max(int(G[i, i]) for i in range(rank))
    # Rounding coordinates in a fundamental parallelepiped pays (rank/2)*maxlen.
    cover2 = fmpq(rank * rank * maxsq, 4)
    lowG = LL * LL.transpose()
    hg = HH * HH.transpose()
    kernelG = kernel * kernel.transpose()
    ratio = kernelG.det() / lowG.det()
    require(
        fmpq(a - 2) ** (2 * rank) <= ratio <= fmpq(a + 2) ** (2 * rank),
        'exact determinant bounds for multiplication by the primitive linear factor',
    )
    result = dict(
        h=h,
        a=a,
        D=D,
        lower_rank=rank,
        upper_rank=n,
        primitive_index=1,
        logcov_low=logq(lowG.det()) / 2,
        logcov_high=logq(hg.det()) / 2,
        logcov_kernel=logq(kernelG.det()) / 2,
        logcov_evaluation_quotient=(logq(hg.det()) - logq(kernelG.det())) / 2,
        kernel_basis_log_range=[
            logq(fmpq(min(int(G[i, i]) for i in range(rank)))) / 2,
            logq(fmpq(maxsq)) / 2,
        ],
        kernel_rounding_log_upper=logq(cover2) / 2,
        kernel_rounding_squared_bound=str(cover2),
    )
    if D == 5:
        emit('real_source_operator_start', rank=n)
        EV = high['V'] * high['EV']
        HinvEV = hg.inv() * EV
        TS = (EV.transpose() * HinvEV).inv()
        lift = HinvEV * TS
        require(
            EV.transpose() * lift
            == fmpq_mat([[int(i == j) for j in range(60)] for i in range(60)]),
            'minimum-coefficient real lift maps back to each physical source vector',
        )
        require(hg * lift == EV * TS, 'real lift satisfies the exact normal equations')
        trace = sum((TS[i, i] for i in range(60)), fmpq(0))
        require(trace > 0, 'positive exact real-source operator bound')
        result['real_source_operator_log_upper'] = logq(trace) / 2
        result['real_source_operator_squared_bound'] = str(trace)
        require(
            trace < 2**24 and cover2 < 2**210,
            'exact finite coefficient-completion powers, before taking logarithms',
        )
        original = build(h, a)
        physical = fmpq_mat(original['R']) * original['L']
        S = original['Q'].inv() * physical * physical.transpose()
        source_trace = sum((S[i, i] for i in range(55)), fmpq(0))
        ceiling = (
            int(source_trace.p).bit_length() - int(source_trace.q).bit_length() + 2
        ) // 2
        while source_trace > fmpq(2) ** (2 * ceiling):
            ceiling += 1
        require(
            source_trace > 0 and source_trace <= fmpq(2) ** (2 * ceiling),
            'exact original quotient-to-physical-source operator bound',
        )
        result.update(
            original_source_operator_log_upper=logq(source_trace) / 2,
            original_source_operator_squared_bound=str(source_trace),
            original_source_operator_power_ceiling=ceiling,
            original_quotient_to_integer_polynomial_power=ceiling + 12,
        )
    emit(
        'polynomial_kernel_result',
        **{k: v for k, v in result.items() if 'squared_bound' not in k},
    )
    return result
