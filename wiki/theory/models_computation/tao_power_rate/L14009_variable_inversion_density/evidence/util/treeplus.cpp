// treeplus.py generates the upper coefficients for the time check.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <thread>
#include <vector>

#ifdef NDEBUG
#error Leave assertions enabled
#endif

using Wide = std::uint64_t;
using U = std::uint32_t;
using Small = std::uint16_t;
constexpr U S = 1u << 17, F = 1u << 16, B = 1u << 24;
constexpr U n = 1162261467;   // 3^19
constexpr U r = n/3;
constexpr U principal = 4550204, long_side = 12742066, short_side = 24467204;

template<class Function> void parallel(Function task) {
    std::vector<std::thread> threads;
    for (U i = 0; i < 10; ++i)
        threads.emplace_back(task, U(Wide(r)*i/10), U(Wide(r)*(i+1)/10));
    for (auto &t : threads) t.join();
}

// Upper bound for S*(x/S)^16 using four successive squarings.
U power16(Wide x) {
    for (U j = 0; j < 4; ++j) x = (x*x+S-1)/S;
    assert(x <= UINT32_MAX);
    return U(x);
}

struct Means {
    std::vector<U> upper, multiplier;
    Means() : upper(S+1), multiplier(2*S+1) {
        for (U i = 0; i <= S; ++i) upper[i] = power16(i);
        U m = S;
        for (int i = 2*S; i >= 0; --i) {
            while (Wide(power16(m+1))*(S+i) <= 3*Wide(S)*S) ++m;
            assert(m < S+S/8);
            multiplier[i] = m;
        }
    }
    // Lower bound for the order -16 mean of a trit fibre.
    U operator()(U x, U y, U z) const {
        if (x > y) std::swap(x, y);
        if (x > z) std::swap(x, z);
        Wide base = Wide(x)*S;
        U q = upper[(base+y-1)/y]+upper[(base+z-1)/z];
        Wide val = Wide(x)*multiplier[q]/S;
        assert(val && val <= UINT32_MAX);
        return U(val);
    }
};

std::vector<Small> split() {
    Means mean;
    std::vector<U> c(n, B), next(n), d(r);
    std::vector<Small> secondary;
    for (int pass = 0; pass <= 94; ++pass) {
        bool verify = pass == 94;
        if (verify) {
            std::vector<U>().swap(next);
            secondary.resize(n);
        }
        parallel([&](U start, U end) {
            for (U i = start; i < end; ++i)
                d[i] = mean(c[i], c[i+r], c[i+2*r]);
        });
        Wide limit = 64ull*c[1];
        parallel([&](U start, U end) {
            U h = (12ull*start+2)%n;
            auto row = [&](U i, Wide extra) {
                Wide main = Wide(principal)*c[h];
                if (verify) {
                    Wide q = std::min<Wide>(F, main/((B/F)*Wide(c[i])));
                    assert(q && (F-q)*(B/F)*c[i] <= extra);
                    secondary[i] = Small(F-q);
                } else {
                    Wide value = std::min((main+extra)/B, limit);
                    assert(value && value <= UINT32_MAX);
                    next[i] = U(value);
                }
                h += 4;
                if (h >= n) h -= n;
            };
            for (U i = start; i < end; ++i) {
                row(3*i, Wide(long_side)*d[(4*i)%r]);
                row(3*i+1, 0);
                row(3*i+2, Wide(short_side)*d[(2*i+1)%r]);
            }
        });
        if (!verify) c.swap(next);
    }
    auto bounds = std::minmax_element(c.begin(), c.end());
    std::printf("c min/max %u %u, c(5) %u\n", *bounds.first, *bounds.second, c[1]);
    std::fflush(stdout);
    assert(*bounds.first >= 1282709 && *bounds.second <= 351636992);
    return secondary;
}

struct Coeff {
    U principal, secondary;
};

int main() {
    std::ifstream input("upper.txt");
    std::vector<Coeff> coeff[2];
    for (auto &side : coeff) {
        side.resize(F);
        for (auto &row : side) {
            input >> row.principal >> row.secondary;
            assert(input && row.principal < (1u<<25) && row.secondary < (1u<<25));
        }
    }
    const auto secondary = split();
    std::vector<Small> v(n, 30000), next(n), d(r);
    for (int pass = 0; pass <= 148; ++pass) {
        bool verify = pass == 148;
        parallel([&](U start, U end) {
            for (U i = start; i < end; ++i)
                d[i] = std::max({v[i], v[i+r], v[i+2*r]});
        });
        parallel([&](U start, U end) {
            U h = (12ull*start+2)%n;
            auto row = [&](U i, U side, U maximum) {
                auto a = coeff[side][secondary[i]];
                Wide val = (Wide(a.principal)*v[h]+Wide(a.secondary)*maximum+B-1)/B;
                assert(val && val <= UINT16_MAX);
                if (verify) assert(val <= v[i]);
                next[i] = Small(val);
                h += 4;
                if (h >= n) h -= n;
            };
            for (U i = start; i < end; ++i) {
                row(3*i, 0, d[(4*i)%r]);
                row(3*i+1, 0, 0);
                row(3*i+2, 1, d[(2*i+1)%r]);
            }
        });
        if (!verify) v.swap(next);
    }
    auto bounds = std::minmax_element(v.begin(), v.end());
    std::printf("v min/max %d %d, v(5) %d\n", *bounds.first, *bounds.second, v[1]);
    assert(*bounds.first >= 20017 && *bounds.second <= 35671);
}
