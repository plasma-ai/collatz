// C++17. Check the mixed fourfold sum used in near.md, with one narrow
// summand. A bit in position j denotes the nonnegative integer j.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Bits = std::vector<U>;
constexpr U words = (U(1) << 23) / 64;
constexpr U M = 276168;
constexpr U window = 8631;  // in 64-bit words
constexpr U narrow = 276;
constexpr U holes = 18895;
constexpr U max_min_numerator = 17857;
constexpr U length = U(1) << 26;
constexpr U carry = (max_min_numerator + 2) / 3 + 243*narrow;

static_assert(243*M+40 == length && window*64 >= 2*M-1 && window <= words);
static_assert(100*holes < 7*M);
constexpr U sixth(U x) { return x*x*x*x*x*x; }
// (.93)^6 > .646 and (.646)^6 > .07. The products fit in 64 bits.
static_assert(sixth(93) > 646*U(1000000000));
static_assert(100*sixth(646) > 7*sixth(1000));
static_assert(4*100*1000 <= 4124*97);
// 1/ln(2) < 1000/693. Bound the two errors by .00158 and .00002.
static_assert(100000*1000*carry < 158*693*(243*M));
static_assert(100000*U(40)*(26*693+1000) < 2*693*length);

void advance(Bits &p, Bits &scratch, const std::vector<U> &moves) {
    std::fill(scratch.begin(), scratch.end(), 0);
    for (U t : moves) {
        U i = t / 64, r = t % 64;
        if (i >= words) continue;
        if (r == 0) {
            for (U j = 0; j < words-i; ++j) scratch[i+j] |= p[j];
        } else {
            scratch[i] |= p[0] << r;
            for (U j = 1; j < words-i; ++j)
                scratch[i+j] |= (p[j] << r) | (p[j-1] >> (64-r));
        }
    }
    p.swap(scratch);
}

U fewest_missing(const Bits &p) {
    U count = 0, best = 0;
    for (U i = 0; i < words; ++i) {
        count += __builtin_popcountll(p[i]);
        if (i >= window) count -= __builtin_popcountll(p[i-window]);
        if (i+1 >= window) best = std::max(best, count);
    }
    return 64*window - best;
}

int main() {
    std::vector<std::vector<U>> residues(729);
    for (int i = 0; i < 31; ++i)
    for (int j = 0; j < i; ++j)
    for (int k = 0; k < j; ++k)
    for (int l = 0; l < k; ++l)
    for (int r = 0; r < l; ++r) {
        U n = (U(1)<<i) + (U(3)<<j) + (U(9)<<k) + (U(27)<<l) + (U(81)<<r);
        residues[n % 729].push_back(n / 729);
    }
    U largest_min = 0;
    for (U a = 1; a < 729; ++a) if (a % 3) {
        auto &s = residues[a];
        if (s.empty()) throw std::logic_error("missing residue");
        U lo = *std::min_element(s.begin(), s.end());
        largest_min = std::max(largest_min, 729*lo+a);
        for (U &x : s) x -= lo;
    }
    if (largest_min > max_min_numerator) throw std::logic_error("large minimum");

    Bits p(words), scratch(words);
    U worst = 0, arg = 0, checked = 0;
    for (U a = 1; a < 729; ++a) if (a % 3) {
        const auto &s = residues[a];              // output trit 2
        const auto &t = residues[(a+243)%729];    // output trit 1
        std::vector<U> small;
        for (U x : s) if (x <= narrow) small.push_back(x);
        std::fill(p.begin(), p.end(), 0);
        p[0] = 1;
        advance(p, scratch, small);
        advance(p, scratch, s);
        advance(p, scratch, t);
        advance(p, scratch, t);
        U missing = fewest_missing(p);
        if (missing > worst) {
            worst = missing;
            arg = a;
        }
        ++checked;
    }
    std::cout << "Residues checked " << checked << "\nLargest minimum numerator "
              << largest_min << "\nMaximum missing " << worst << " at residue " << arg << '\n';
    if (checked != 486 || worst > holes) throw std::logic_error("coverage failed");
}
