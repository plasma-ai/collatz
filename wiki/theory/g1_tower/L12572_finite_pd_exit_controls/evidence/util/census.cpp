// Exact finite present-dominated exit and post-run transition tests.
// No statistical independence or asymptotic conclusion is assumed.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <stdexcept>
#include <vector>

using U = uint64_t;
struct Summary {
    U next = 0;
    uint16_t D = 65535, h[3] = {0,0,0}, distance = 0;
};
const int thresholds[3] = {2,4,8};
std::vector<Summary> memo;
std::set<U> deep;
U transitions = 0, max_state = 0;

int depth(U x) {
    if (x == std::numeric_limits<U>::max()) throw std::runtime_error("depth overflow");
    return __builtin_ctzll(x+1);
}
U step(U x) {
    if (x & 1) {
        __uint128_t y = (3*(__uint128_t)x+1)/2;
        if (y > std::numeric_limits<U>::max()) throw std::runtime_error("state overflow");
        return (U)y;
    }
    return x/2;
}

Summary evaluate(U x) {
    std::vector<U> path;
    while (x >= memo.size() || memo[x].D == 65535) {
        path.push_back(x);
        max_state = std::max(max_state,x);
        x = step(x);
        if (path.size() > 1000000) throw std::runtime_error("unresolved orbit");
    }
    Summary tail = memo[x];
    while (!path.empty()) {
        U y = path.back(); path.pop_back();
        int v = depth(y);
        Summary s;
        s.D = std::max(3*v,(int)tail.D-2);
        bool pd = s.D == 3*v;
        s.next = pd ? y : tail.next;
        if (!pd && tail.distance >= 65534) throw std::runtime_error("distance overflow");
        s.distance = pd ? 0 : tail.distance+1;
        for (int j=0;j<3;++j) {
            if (tail.h[j] >= 65534) throw std::runtime_error("horizon overflow");
            s.h[j] = pd && v <= thresholds[j] ? 0 : tail.h[j]+1;
        }
        if (pd && v >= 8) deep.insert(y);
        if (y < memo.size()) memo[y] = s;
        tail = s;
        ++transitions;
    }
    return tail;
}

int main(int argc,char** argv) {
    int bits = argc > 1 ? std::stoi(argv[1]) : 24;
    const U limit = U(1)<<bits;
    memo.resize(limit);
    memo[1].D = 3; memo[1].next = 1;
    std::array<U,3> worst = {1,1,1};
    std::array<int,3> besth = {0,0,0}, bestb = {1,1,1};
    for (U x=1;x<limit;++x) {
        Summary s = evaluate(x);
        int b = 64-__builtin_clzll(x);
        for (int j=0;j<3;++j) if (s.h[j]*bestb[j] > besth[j]*b) {
            besth[j] = s.h[j]; bestb[j] = b; worst[j] = x;
        }
    }
    // Deduplicate orbit events: an event is the integer state itself.
    const std::vector<U> events(deep.begin(),deep.end());
    std::map<int,U> next_depth_counts;
    std::map<std::pair<int,int>,U> pair_counts;
    U shallow = 0, deep_next = 0, deep_within_collar = 0;
    U worst_gap_state = 0; int worst_gap = -1;
    for (U x: events) {
        int v = depth(x); U after = x;
        for (int j=0;j<v;++j) after = step(after);
        if (after & 1) throw std::runtime_error("incomplete odd run");
        Summary s = evaluate(after);
        int vp = depth(s.next), g = s.distance;
        ++next_depth_counts[vp]; ++pair_counts[{g,vp}];
        if (vp < 8) ++shallow;
        else { ++deep_next; if (2*g <= 3*vp) ++deep_within_collar; }
        if (g > worst_gap) {worst_gap = g; worst_gap_state = x;}
    }
    std::cout << "{\"limit\":" << limit << ",\"computed_transitions\":" << transitions
              << ",\"max_visited_state\":" << max_state << ",\"exit_maxima\":[";
    for (int j=0;j<3;++j) {
        if(j)std::cout<<",";
        std::cout<<"{\"V\":"<<thresholds[j]<<",\"start\":"<<worst[j]
                 <<",\"first_pd_time\":"<<besth[j]<<",\"bits\":"<<bestb[j]<<"}";
    }
    std::cout<<"],\"deduplicated_deep_pd_events\":"<<events.size()
             <<",\"next_depth_below8\":"<<shallow<<",\"next_depth_at_least8\":"<<deep_next
             <<",\"deep_next_within_collar\":"<<deep_within_collar
             <<",\"worst_gap\":"<<worst_gap<<",\"worst_gap_state\":"<<worst_gap_state
             <<",\"next_depth_counts\":{";
    bool first=true;
    for(auto [v,count]:next_depth_counts) {if(!first)std::cout<<",";first=false;std::cout<<"\""<<v<<"\":"<<count;}
    std::cout<<"},\"gap_depth_counts\":[";
    first=true;
    for(auto [pair,count]:pair_counts) {if(!first)std::cout<<",";first=false;std::cout<<"["<<pair.first<<","<<pair.second<<","<<count<<"]";}
    std::cout<<"],\"logarithmic_candidates\":[";
    for (int j=0;j<3;++j) {
        if(j)std::cout<<",";
        std::cout<<"["; first=true;
        for (U x=2;x<limit;++x) {
            int b=64-__builtin_clzll(x), h=memo[x].h[j];
            // log2(x)>=b-1 and the attained bit-ratio is a lower bound
            // for the maximum logarithmic ratio. Everything omitted is
            // therefore certified unable to beat that attained bound.
            if(h*bestb[j]>=besth[j]*(b-1)) {
                if(!first)std::cout<<",";first=false;
                std::cout<<"["<<x<<","<<h<<"]";
            }
        }
        std::cout<<"]";
    }
    std::cout<<"]}\n";
}
