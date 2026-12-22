// Depths 11, 19 and 20 for the first crossing from five.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>

#ifdef NDEBUG
#error Leave assertions enabled
#endif

using Cost = std::uint32_t;
using Wide = std::uint64_t;
constexpr Wide B = 1u << 18;
constexpr int F = 1 << 16;
constexpr int U = 1000;

struct Params {
    unsigned k;
    Wide p, l, s;
    int iterations, passes;
    int weight, credit;  // integer numerator of half units, thousandths
};

// Lower bound for log_2(F / x) in units of 1/65536.
// Normalize into [1,2) and extract the first 16 bits by squaring.
int lower_log(int x) {
    if (!x) return 0;  // will multiply by zero
    assert(x > 0 && x <= F);
    int result = 0;
    constexpr Wide One = 1u << 30;
    Wide z = One * F / x;
    while (z >= 2 * One) { z >>= 1; ++result; }
    for (int i = 0; i < 16; ++i) {
        z = z * z / One;
        result *= 2;
        if (z >= 2 * One) { z >>= 1; ++result; }
    }
    return result;
}

template<class Function> void parallel(unsigned size, Function task) {
    unsigned count = size < 100000 ? 1 : 8;
    std::vector<std::thread> threads;
    for (unsigned j = 0; j < count; ++j)
        threads.emplace_back(task, unsigned(Wide(size)*j/count),
                             unsigned(Wide(size)*(j+1)/count));
    for (auto &t : threads) t.join();
}

void check(const Params a) {
    unsigned n = 1;
    for (unsigned j = 1; j < a.k; ++j) n *= 3;
    assert(n <= 1162261467);
    auto head = [n](unsigned i){return unsigned((4ull*i+2)%n);};
    const unsigned r = n/3;
    std::vector<Cost> c(n, 1u<<(a.k==20 ? 20 : 22)), d(r), z(n);
    std::vector<std::uint16_t> b;

    for (int t = 0; t < a.iterations; ++t) {
        if (t+1 == a.iterations) { std::vector<Cost>().swap(z); b.resize(n); }
        parallel(r, [&](unsigned start, unsigned end) {
            for (unsigned i = start; i < end; ++i)
                d[i] = std::min({c[i], c[i+r], c[i+2*r]});
        });
        parallel(r, [&](unsigned start, unsigned end) {
            auto row = [&](unsigned i, Wide extra) {
                Wide primary = a.p * c[head(i)];
                Wide val = (primary + extra)/B;
                assert(val && val <= UINT32_MAX);
                if (t+1 != a.iterations) {
                    if (a.k == 20) val = std::min<Wide>(val, 64ull*c[1]);
                    z[i] = Cost(val);
                }
                if (t+1 == a.iterations) {
                    // Choose principal probability q/F as large as the row allows.
                    Wide q = std::min<Wide>(F, primary / (4ull*c[i]));
                    assert(q && (F-q)*4ull*c[i] <= extra);
                    b[i] = std::uint16_t(F-q);
                }
            };
            for (unsigned i = start; i < end; ++i) {
                row(3*i,   a.l * d[(4*i)%r]);
                row(3*i+1, 0);
                row(3*i+2, a.s * d[(2*i+1)%r]);
            }
        });
        if (t+1 != a.iterations) c.swap(z);
    }
    auto range = std::minmax_element(c.begin(), c.end());
    std::printf("k=%u, c min/max %u %u, c(5) %u\n",a.k,*range.first,*range.second,c[1]);
    std::fflush(stdout);
    auto ratio = a.k == 11 ? 35ull : a.k == 19 ? 732ull : 64ull;
    assert(*range.second <= ratio*c[1]);
    std::vector<Cost>().swap(c);
    std::vector<Cost>().swap(z);
    std::vector<Cost>().swap(d);

    // Lower bounds for (1+w) H_2 - w E[log_2(size ratio)] - credit Pr[side].
    std::vector<std::int64_t> gain[2];
    for (int side = 0; side < 2; ++side) {
        int logcost = side ? -584 : 416;
        for (int y = 0; y < F; ++y) {
            int x = F-y;
            auto entropy = (Wide(x)*lower_log(x)+Wide(y)*lower_log(y))*U/F;
            auto cost = 2ll*U*x + std::int64_t(logcost)*y;
            auto twice = std::int64_t(entropy)*(2+a.weight)
                         - cost*a.weight - 2ll*a.credit*y;
            gain[side].push_back((twice >= 0 ? twice : twice-1)/2);
        }
    }
    std::vector<std::int16_t> v(n), next(n), m(r);
    for (int t = 0; t < a.passes; ++t) {
        parallel(r,[&](unsigned start,unsigned end) {
            for (unsigned i = start; i < end; ++i)
                m[i] = std::min({v[i], v[i+r], v[i+2*r]});
        });
        parallel(r,[&](unsigned start,unsigned end) {
            auto row = [&](unsigned i, int side, int minval) {
                int y = b[i], x=F-y;
                std::int64_t val = gain[side][y] + std::int64_t(x)*v[head(i)] + std::int64_t(y)*minval;
                auto value = (val >= 0 ? val : val-F+1)/F;
                assert(value >= INT16_MIN && value <= INT16_MAX);
                next[i] = std::int16_t(value);
            };
            for (unsigned i = start; i < end; ++i) {
                row(3*i, 0, m[(4*i)%r]);
                row(3*i+1, 0, 0);
                row(3*i+2, 1, m[(2*i+1)%r]);
            }
        });
        if (t+1 != a.passes) v.swap(next);
    }
    auto bounds=std::minmax_element(v.begin(),v.end());
    int slack=INT32_MAX;
    for (unsigned i=0;i<n;++i) slack=std::min(slack,next[i]-v[i]);
    std::printf("v min/max %d %d, slack %d\n",*bounds.first,*bounds.second,slack);
    std::fflush(stdout);
    const int span = a.k == 11 ? 4512 : a.k == 19 ? 24234 : 25423;
    assert(*bounds.second - *bounds.first <= span && slack >= 0);
    assert(a.credit + slack >= 484);
}

int main(int argc, char** argv) {
    int k = argc>1 ? std::atoi(argv[1]) : 11;
    if (k==11) check({11,81810,205869,368516,80,100,2,500});
    else if (k==19) check({19,74327,201811,379002,130,150,5,475});
    else if (k==20) check({20,73752,201486,379864,136,172,5,475});
    else return 1;
}
