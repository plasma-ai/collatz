#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <vector>

// Exact exhaustive scope.
static int N0 = 22;
static constexpr int JMAX = 18;
static constexpr int MAX_ORBIT_STEPS = 10000;
static constexpr std::array<int, 3> VS{1, 2, 5};
static constexpr std::array<int, 3> JS{14, 16, 18};

using u64 = std::uint64_t;
using u128 = __uint128_t;

static u64 T(u64 x) {
    if (x & 1ULL) {
        u128 y = u128(3) * x + 1;
        if (y > std::numeric_limits<u64>::max()) std::exit(3);
        return static_cast<u64>(y / 2);
    }
    return x / 2;
}

static int depth(u64 x) {
    if (x == std::numeric_limits<u64>::max()) std::exit(3);
    return std::countr_zero(x + 1);
}

static std::array<bool, 3> all_pre_tape_pd_compliant(u64 n) {
    std::vector<u64> xs;
    xs.reserve(512);
    u64 x = n;
    int steps = 0;
    while (x != 1) {
        xs.push_back(x);
        x = T(x);
        if (++steps > MAX_ORBIT_STEPS) {
            std::cerr << "orbit cap at n=" << n << "\n";
            std::exit(4);
        }
    }
    xs.push_back(1);
    xs.push_back(2);
    xs.push_back(1);

    int len = static_cast<int>(xs.size());
    std::vector<int> a(len), b(len), suf(len);
    for (int k = 0; k < len; ++k) {
        a[k] = depth(xs[k]);
        b[k] = 3 * a[k] - 2 * k;
    }
    int run = std::numeric_limits<int>::min() / 4;
    for (int k = len - 1; k >= 0; --k) {
        run = std::max(run, b[k]);
        suf[k] = run;
    }

    std::array<bool, 3> good{true, true, true};
    for (int r = 0; r < len; ++r) {
        bool anchor = (xs[r] & 1ULL) && (r == 0 || !(xs[r - 1] & 1ULL));
        if (!anchor || b[r] != suf[r]) continue;
        int e = r + a[r];
        if (e >= len) continue;
        int q = std::max(0, suf[e] + 2 * e);
        if (r < N0) {
            for (std::size_t i = 0; i < VS.size(); ++i)
                if (q <= VS[i]) good[i] = false;
        }
    }
    return good;
}

static std::uint32_t continuation_word(u64 n) {
    u64 x = n;
    for (int k = 0; k < N0; ++k) x = T(x);
    std::uint32_t word = 0;
    for (int j = 0; j < JMAX; ++j) {
        if (x & 1ULL) word |= (1U << j);
        x = T(x);
    }
    return word;
}

static std::uint32_t design_index(int D, int m, int J) {
    std::vector<int> w;
    w.push_back(0);  // delimiter in Statement F
    for (int block = 0; block < m; ++block) {
        for (int i = 0; i < D; ++i) w.push_back(1);
        w.push_back(0);
    }
    while (static_cast<int>(w.size()) < J) w.push_back(0);
    if (static_cast<int>(w.size()) != J) return std::numeric_limits<std::uint32_t>::max();
    std::uint32_t idx = 0;
    for (int j = 0; j < J; ++j)
        if (w[j]) idx |= (1U << j);
    return idx;
}

int main(int argc, char **argv) {
    if (argc == 2) {
        N0 = std::stoi(argv[1]);
        if (N0 < 18 || N0 > 24) {
            std::cerr << "N0 argument must lie in [18,24]\n";
            return 2;
        }
    } else if (argc != 1) {
        std::cerr << "usage: probe [N0]\n";
        return 2;
    }
    std::vector<u64> full(1U << JMAX, 0);
    std::array<std::vector<u64>, 3> filtered{
        std::vector<u64>(1U << JMAX, 0),
        std::vector<u64>(1U << JMAX, 0),
        std::vector<u64>(1U << JMAX, 0)};
    std::array<u64, 3> filtered_total{0, 0, 0};
    u64 total = 0;

    for (u64 n = 1; n < (1ULL << N0); n += 2) {
        std::uint32_t w = continuation_word(n);
        auto good = all_pre_tape_pd_compliant(n);
        ++full[w];
        for (std::size_t i = 0; i < VS.size(); ++i) {
            if (good[i]) {
                ++filtered[i][w];
                ++filtered_total[i];
            }
        }
        ++total;
    }

    std::cout << "EXHAUSTIVE N0=" << N0 << " odd seeds=" << total
              << ", Jmax=" << JMAX << ", orbit cap=" << MAX_ORBIT_STEPS << "\n";
    for (std::size_t vi = 0; vi < VS.size(); ++vi)
        std::cout << "V=" << VS[vi] << " all-pre-tape-pd-compliant seeds="
                  << filtered_total[vi] << "\n";

    for (int J : JS) {
        const std::size_t size = 1U << J;
        const std::size_t tail_factor = 1U << (JMAX - J);
        std::vector<u64> f(size, 0);
        std::array<std::vector<u64>, 3> g{
            std::vector<u64>(size, 0), std::vector<u64>(size, 0),
            std::vector<u64>(size, 0)};
        for (std::size_t idx = 0; idx < (1U << JMAX); ++idx) {
            std::size_t short_idx = idx & (size - 1);
            f[short_idx] += full[idx];
            for (std::size_t vi = 0; vi < VS.size(); ++vi)
                g[vi][short_idx] += filtered[vi][idx];
        }
        (void)tail_factor;

        auto stats = [size](const std::vector<u64> &v, u64 population) {
            long double mean = static_cast<long double>(population) / size;
            long double variance = 0;
            u64 minv = std::numeric_limits<u64>::max();
            u64 zeros = 0;
            for (u64 c : v) {
                long double d = c - mean;
                variance += d * d;
                minv = std::min(minv, c);
                zeros += c == 0;
            }
            variance /= size;
            long double vm = mean > 0 ? variance / mean : 0;
            return std::tuple<long double, long double, u64, u64>{mean, vm, minv, zeros};
        };

        auto [mean0, vm0, min0, z0] = stats(f, total);
        std::cout << "\nJ=" << J << " FULL mean=" << std::fixed << std::setprecision(6)
                  << static_cast<double>(mean0) << " var/mean="
                  << static_cast<double>(vm0) << " min=" << min0 << " zeros=" << z0
                  << "/" << size << "\n";

        for (std::size_t vi = 0; vi < VS.size(); ++vi) {
            auto [mean, vm, minv, zeros] = stats(g[vi], filtered_total[vi]);
            std::cout << "  V=" << VS[vi] << " FILTER mean="
                      << static_cast<double>(mean) << " var/mean="
                      << static_cast<double>(vm) << " min=" << minv
                      << " zeros=" << zeros << "/" << size << "\n";
            std::cout << "    designs (D,m,raw,filtered,ratio_to_independence):";
            for (int D = 2; D <= 5; ++D) {
                for (int m : {2, 3}) {
                    auto idx = design_index(D, m, J);
                    if (idx == std::numeric_limits<std::uint32_t>::max()) continue;
                    u64 raw = f[idx];
                    u64 count = g[vi][idx];
                    long double expected =
                        static_cast<long double>(raw) * filtered_total[vi] / total;
                    long double ratio = expected > 0 ? count / expected : 0;
                    std::cout << " (" << D << "," << m << "," << raw << ","
                              << count << "," << std::setprecision(3)
                              << static_cast<double>(ratio) << ")";
                }
            }
            int statement_D = (VS[vi] + 3 + 2) / 3;  // ceil((V+3)/3)
            auto statement_idx = design_index(statement_D, 3, J);
            if (statement_idx != std::numeric_limits<std::uint32_t>::max()) {
                std::cout << "\n    Statement-F pattern D=" << statement_D
                          << ",m=3 count=" << g[vi][statement_idx]
                          << " (unfiltered=" << f[statement_idx] << "; "
                          << "independence expectation="
                          << std::setprecision(6)
                          << static_cast<double>(
                                 static_cast<long double>(f[statement_idx]) *
                                 filtered_total[vi] / total)
                          << ")";
            }
            std::cout << "\n";
        }
    }
    std::cout << "\nPASS designed-family conditional census\n";
}
