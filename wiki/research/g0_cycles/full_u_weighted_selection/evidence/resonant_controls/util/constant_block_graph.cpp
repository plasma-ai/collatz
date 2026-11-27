// Complete graph for positive odd rational cycles of denominator dividing 251,
// each block containing 25 odd steps and exactly 40 divisions by two.
// The exact contraction bound confines every scaled boundary to [844,18418738].
// Built and checked by the owning evidence/main.py entry point.
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>

int main() {
    constexpr uint64_t LO=844, HI=18418738, FORCING=251;
    const uint32_t size=HI/2+1;
    std::vector<uint32_t> edge(size,0), seen(size,0);
    uint64_t retained=0;
    for (uint64_t n=LO|1; n<=HI; n+=2) {
        uint64_t cur=n;
        unsigned clock=0, steps=0;
        for (; steps<25; ++steps) {
            const uint64_t p=3*cur+FORCING;
            const unsigned e=__builtin_ctzll(p);
            cur=p>>e;
            clock+=e;
            if (clock>40) break;
        }
        if (steps==25 && clock==40 && cur>=LO && cur<=HI) {
            if ((static_cast<int64_t>(cur)-static_cast<int64_t>(n))%251 != 0) {
                std::cerr << "Residue preservation failed\n";
                return 1;
            }
            edge[n/2]=cur/2;
            ++retained;
        }
    }
    std::cout << "interval " << LO << ' ' << HI << "; retained edges " << retained << '\n';
    // A second, unaccelerated replay checks the entire edge domain.
    for (uint64_t n=LO|1; n<=HI; n+=2) {
        uint64_t cur=n;
        unsigned odd_steps=0;
        for (unsigned time=0; time<40; ++time) {
            if (cur&1) {
                cur=(3*cur+FORCING)/2;
                ++odd_steps;
            } else cur/=2;
        }
        const uint32_t expected=(odd_steps==25 && (cur&1) && cur>=LO && cur<=HI)
            ? static_cast<uint32_t>(cur/2) : 0;
        if (edge[n/2]!=expected) {
            std::cerr << "Accelerated and shortcut methods disagree at " << n << '\n';
            return 1;
        }
    }
    std::cout << "all edges agree with exact 40-step shortcut replay\n";
    unsigned cycles=0;
    for (uint32_t root=LO/2;root<size;++root) {
        if (seen[root] || !edge[root]) continue;
        uint32_t cur=root;
        const uint32_t mark=root+1;
        while (edge[cur] && seen[cur]==0) {
            seen[cur]=mark;
            cur=edge[cur];
        }
        if (edge[cur] && seen[cur]==mark) {
            ++cycles;
            const uint32_t start=cur;
            std::vector<uint64_t> cyc;
            do {
                cyc.push_back(2*cur+1);
                cur=edge[cur];
            } while (cur!=start);
            std::cout << "cycle " << cycles << " length " << cyc.size() << " boundaries";
            for (auto v:cyc) std::cout << ' ' << v;
            std::cout << '\n';
        }
    }
    std::cout << "total cycles " << cycles << '\n';
}
