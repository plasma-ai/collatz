// Complete finite first-descent certificates for avoidance of a target set.
// No Collatz theorem or cached stopping times are premises. Reject overflow,
// nondecreasing cycles or exhausted clocks; they are never counted as success.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using U = __uint128_t;

std::string decimal(U x) {
    if (!x) return "0";
    std::string s;
    while(x) {s.push_back('0'+x%10);x/=10;}
    std::reverse(s.begin(),s.end());return s;
}

int main(int argc, char** argv) {
    if(argc<3) return 2;
    const uint64_t bound=std::stoull(argv[1]);
    std::vector<uint64_t> targets;
    for(int i=2;i<argc;++i)targets.push_back(std::stoull(argv[i]));
    std::sort(targets.begin(),targets.end());
    if(bound<2||targets.front()<bound)return 2;
    auto start=std::chrono::steady_clock::now();
    uint64_t steps=0,max_steps=0,max_start=0;
    U maximum=1;
    for(uint64_t q=1;q<bound;++q) {
        // q=1 has the explicitly checked two-cycle 1,2, neither a target.
        if(q==1) {
            if(std::binary_search(targets.begin(),targets.end(),1) ||
               std::binary_search(targets.begin(),targets.end(),2))return 2;
            continue;
        }
        U x=q;
        uint64_t length=0;
        do {
            if(x>=targets.front() && x<=targets.back() &&
               std::binary_search(targets.begin(),targets.end(),(uint64_t)x)){
                std::cout<<"{\"outcome\":\"hit\",\"first_start\":"<<q
                    <<",\"target\":"<<(uint64_t)x<<",\"clock\":"<<length
                    <<",\"checked_smaller_starts\":"<<q-1<<"}\n";
                return 0;
            }
            if(++length>1000000){std::cout<<"{\"outcome\":\"unresolved_clock\",\"start\":"<<q<<"}\n";return 3;}
            if(x&1){
                if(x>(~U(0)-1)/3){std::cout<<"{\"outcome\":\"overflow\",\"start\":"<<q<<"}\n";return 3;}
                x=(3*x+1)/2;
            }else x/=2;
            if(x>maximum)maximum=x;
            if(x==q){std::cout<<"{\"outcome\":\"unresolved_cycle\",\"start\":"<<q<<"}\n";return 3;}
        } while(x>=q);
        steps+=length;
        if(length>max_steps){max_steps=length;max_start=q;}
    }
    std::cout<<"{\"outcome\":\"all_avoid\",\"exclusive_bound\":"<<bound
      <<",\"checked_starts\":"<<bound-1<<",\"literal_steps\":"<<steps
      <<",\"max_stopping_length\":"<<max_steps<<",\"max_length_start\":"<<max_start
      <<",\"maximum_state\":\""<<decimal(maximum)<<"\",\"seconds\":"
      <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"}\n";
}
