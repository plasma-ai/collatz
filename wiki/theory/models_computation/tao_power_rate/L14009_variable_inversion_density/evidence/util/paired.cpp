// Paired depth-20 tree. Validate the generated time coefficients with paired.py.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <thread>
#include <vector>

#ifdef NDEBUG
#error Leave assertions enabled
#endif

using U = std::uint32_t;
using W = std::uint64_t;
using Small = std::uint16_t;
using Huge = unsigned __int128;
constexpr U B = 1u << 24, F = 1u << 16, S = 1u << 17;
constexpr U n = 1162261467, r = n/3; // n = 3^19
constexpr W P = 329518, A = 4526611, Q = 1221311;
constexpr W L = 12734946, M = 6614907, T = 24517177;

template<class Function> void parallel(Function task) {
    std::vector<std::thread> threads;
    for (U i = 0; i < 10; ++i)
        threads.emplace_back(task, U(W(r)*i/10), U(W(r)*(i+1)/10));
    for (auto &t : threads) t.join();
}

U add(U x, U y) {
    U z = x+y;
    return z < n ? z : z-n;
}

// Lower bound for the order -16 power mean, as in treeplus.
U power16(W x) {
    for (int j = 0; j < 4; ++j) x = (x*x+S-1)/S;
    assert(x <= UINT32_MAX);
    return U(x);
}

struct Means {
    std::vector<U> upper, multiplier;
    Means() : upper(S+1), multiplier(2*S+1) {
        for (U i = 0; i <= S; ++i) upper[i] = power16(i);
        U m = S;
        for (int i = 2*S; i >= 0; --i) {
            while (W(power16(m+1))*(S+i) <= 3*W(S)*S) ++m;
            assert(m < S+S/8);
            multiplier[i] = m;
        }
    }

    U operator()(U x, U y, U z) const {
        if (x > y) std::swap(x, y);
        if (x > z) std::swap(x, z);
        W base = W(x)*S;
        U q = upper[(base+y-1)/y]+upper[(base+z-1)/z];
        W val = W(x)*multiplier[q]/S;
        assert(val && val <= UINT32_MAX);
        return U(val);
    }
};

U narrow(W value) {
    assert(value && value <= UINT32_MAX);
    return U(value);
}

struct Split {
    std::vector<Small> side0, side2, left;
};

Split split() {
    Means mean;
    std::vector<U> c(n, B), next(n);
    Split prob;
    for (int pass = 0; pass <= 86; ++pass) {
        bool verify = pass == 86;
        if (verify) {
            std::vector<U>().swap(next);
            prob.side0.resize(r);
            prob.side2.resize(r);
            prob.left.resize(n);
        }
        W limit = 64ull*c[1];
        parallel([&](U start, U end) {
            U j = (4ull*start)%n, k = (2*start+1)%r;
            U p0 = (192ull*start+42)%n;
            U p1 = (12ull*start+6)%n;
            U p2 = (48ull*start+42)%n;
            for (U i = start; i < end; ++i) {
                W main0 = P*c[p0], main1 = A*c[p1], main2 = Q*c[p2];
                auto side = [&](W weight, U current) {
                    W q = std::min<W>(F, weight/((B/F)*W(current)));
                    assert(q);
                    return Small(F-q);
                };
                if (verify) {
                    prob.side0[i] = side(main0, c[3*i]);
                    prob.side2[i] = side(main2, c[3*i+2]);
                    assert(main1 >= W(B)*c[3*i+1]);
                }
                auto pair = [&](U x) {
                    W g = L*c[x], h = M*c[add(x,x+1)];
                    if (verify) prob.left[x] = Huge(prob.side0[i])*g/(g+h);
                    return narrow((g+h)/B);
                };
                U a = mean(pair(j), pair(add(j,r)), pair(add(j,2*r)));
                U b = mean(c[k], c[k+r], c[k+2*r]);
                if (verify) {
                    // Full relative slack even after rounding the principal split.
                    assert(Huge(prob.side0[i])*c[3*i]*1000000 <= Huge(a)*F*999618);
                    assert(Huge(prob.side2[i])*c[3*i+2]*(B/F)*1000000 <= Huge(T)*b*999618);
                } else {
                    next[3*i] = narrow(std::min(limit, main0/B+a));
                    next[3*i+1] = narrow(std::min(limit, main1/B));
                    next[3*i+2] = narrow(std::min(limit, (main2+T*b)/B));
                }
                p0 = add(p0,192);
                p1 = add(p1,12);
                p2 = add(p2,48);
                j = add(j,4);
                k += 2;
                if (k >= r) k -= r;
            }
        });
        if (!verify) c.swap(next);
    }
    auto bounds = std::minmax_element(c.begin(), c.end());
    W total = 0;
    for (U x : c) total += x;
    std::printf("c min/max %u %u, total %llu\n", *bounds.first, *bounds.second,
                static_cast<unsigned long long>(total));
    std::fflush(stdout);
    assert(*bounds.first >= 1260527 && *bounds.second <= 349268736);
    assert(total <= 20100000ull*n);
    return prob;
}

// Entries are upper bounds on q^(71/64) (2^t/3^j)^(5/64) 2^(3j/256).
// Write every entry to disk for exact post-checking.
struct Table {
    std::vector<U> data[7][2];
    Table() {
        std::ofstream out("upper.txt");
        for (U j = 0; j <= 1; ++j) {
            for (U t = 1; t <= 6; ++t) {
                if (j ? t > 3 : t%2) continue;
                double h = ((t-j*std::log2(3.))*2.5+.375*j)/32;
                for (U i = 0; i <= F; ++i) {
                    U value = 1+std::ceil(B*std::pow(double(i)/F, 71./64)*std::exp2(h));
                    assert(value < (1u<<25));
                    data[t][j].push_back(value);
                    out << value << '\n';
                }
            }
        }
        out.close();
        assert(out);
    }
};

int main(int argc, char**) {
    Table table;
    if (argc > 1) return 0; // coefficients only
    const auto prob = split();
    const auto &tab = table.data;
    std::vector<Small> v(n,23500), next(n);
    for (int pass = 1; pass <= 180; ++pass) {
        parallel([&](U start, U end) {
            U j = (4ull*start)%n, k = (2*start+1)%r;
            U p0 = (192ull*start+42)%n;
            U p1 = (12ull*start+6)%n;
            U p2 = (48ull*start+42)%n;
            auto store = [&](U i, W val) {
                val = (val+B-1)/B;
                assert(val && val <= UINT16_MAX);
                next[i] = Small(val);
            };
            for (U i = start; i < end; ++i) {
                U x = prob.side0[i], y = prob.side2[i];
                auto pair = [&](U a) {
                    U g = prob.left[a];
                    assert(g <= x);
                    return W(tab[2][1][g+1])*v[a]+W(tab[3][1][x-g])*v[add(a,a+1)];
                };
                W a = std::max({pair(j), pair(add(j,r)), pair(add(j,2*r))});
                U m = std::max({v[k], v[k+r], v[k+2*r]});
                store(3*i, W(tab[6][0][F-x])*v[p0]+a);
                store(3*i+1, W(tab[2][0][F])*v[p1]);
                store(3*i+2, W(tab[4][0][F-y])*v[p2]+W(tab[1][1][y])*m);
                p0 = add(p0,192);
                p1 = add(p1,12);
                p2 = add(p2,48);
                j = add(j,4);
                k += 2;
                if (k >= r) k -= r;
            }
        });
        if (pass%25 == 0 || pass == 180) {
            U i = 0;
            while (i < n && next[i] <= v[i]) ++i;
            if (i == n) {
                auto bounds = std::minmax_element(v.begin(), v.end());
                std::printf("pass %d, v min/max %u %u\n", pass, U(*bounds.first), U(*bounds.second));
                assert(100*U(*bounds.second) <= 180*U(*bounds.first));
                return 0;
            }
        }
        v.swap(next);
    }
    assert(false);
}
