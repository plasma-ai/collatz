#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>

// The legal firing order is identical to the retained Python implementation.
// Wide arithmetic guards every update; callers replay all final exact rows.
int main() {
    std::size_t n;
    if (!(std::cin >> n) || !n) return 2;
    std::vector<unsigned> e(n);
    std::vector<std::uint64_t> h(n), u(n, 0);
    for (auto &x : e) if (!(std::cin >> x) || x > 20) return 2;
    for (auto &x : h) if (!(std::cin >> x)) return 2;
    const auto bound = std::numeric_limits<std::uint64_t>::max();
    for (unsigned sweep = 1; sweep <= 10000000; ++sweep) {
        bool changed = false;
        for (std::size_t j = 0; j < n; ++j) {
            std::size_t prev = j ? j-1 : n-1;
            std::uint64_t count = h[prev] >> e[prev];
            if (count) {
                if (count > (bound-h[j])/3 || count > bound-u[j]) return 3;
                h[prev] -= count << e[prev];
                h[j] += 3*count;
                u[j] += count;
                changed = true;
            }
        }
        if (!changed) {
            std::cout << "{\"sweeps\":" << sweep << ",\"h\":[";
            for (std::size_t i=0; i<n; ++i) std::cout << (i ? "," : "") << h[i];
            std::cout << "],\"u\":[";
            for (std::size_t i=0; i<n; ++i) std::cout << (i ? "," : "") << u[i];
            std::cout << "]}\n";
            return 0;
        }
    }
    return 4;
}
