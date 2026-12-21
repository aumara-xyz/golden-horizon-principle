// All 105^5 labeled local pairings of the 8 half-edges of doubled K5.
// Build with c++ -O3 -std=c++17 transitions.cpp -o transitions
// Each of ten swaps exchanges the two copies of one edge at both ends.
// Canonical augmentation under this 1024-element group reduces the work.
// No quotient by permutations of the five rooms.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
#include <stdexcept>

using Count = std::int64_t;
using Histogram = std::array<Count,7>;
using Pairing = std::array<int,8>;
using Group = std::vector<int>;
struct Choice {int index, factor;};
void check(bool ok) {if (!ok) throw std::logic_error("check failed");}

std::vector<Pairing> local;
std::vector<int> opposite;
int move_id[105][16], local_bits[5][1024], across[40];
int partner[40];
std::map<unsigned,std::vector<Choice>> cache;
Histogram labeled{}, orbits{}, subset{};

void generate(Pairing& p) {
    int i=0;
    while (i<8 && p[i]!=-1) ++i;
    if (i==8) {
        bool ok=true;
        for(int a=0;a<8;++a) if((a&1)==(p[a]&1)) ok=false;
        if(ok) opposite.push_back(int(local.size()));
        local.push_back(p);
        return;
    }
    for(int j=i+1;j<8;++j) if(p[j]==-1) {
        p[i]=j; p[j]=i;
        generate(p);
        p[i]=p[j]=-1;
    }
}

int slot(int r,int s) {return s-(s>r);}
int exchange(int i,int mask) {return i^((mask>>(i/2))&1);}

void prepare() {
    Pairing p;
    p.fill(-1);
    generate(p);
    check(local.size()==105 && opposite.size()==24);
    for(int i=0;i<105;++i) for(int g=0;g<16;++g) {
        for(int k=0;k<8;++k)
            p[exchange(k,g)]=exchange(local[i][k],g);
        auto f=std::find(local.begin(),local.end(),p);
        check(f!=local.end());
        move_id[i][g]=int(f-local.begin());
    }
    int e=0;
    for(int r=0;r<5;++r) for(int s=r+1;s<5;++s,++e) {
        int i=slot(r,s), j=slot(s,r);
        for(int b=0;b<2;++b) {
            int u=8*r+2*i+b, v=8*s+2*j+b;
            across[u]=v; across[v]=u;
        }
        for(int g=0;g<1024;++g) if((g>>e)&1) {
            local_bits[r][g]|=1<<i;
            local_bits[s][g]|=1<<j;
        }
    }
}

// Exact rank by Bareiss elimination. Entries after each step are minors.
// Each original row has l1 norm at most four, hence minors <= 4^4.
int rank_q(int a[4][10],int cols) {
    int r=0, last=1;
    for(int j=0;j<cols && r<4;++j) {
        int p=r;
        while(p<4 && !a[p][j]) ++p;
        if(p==4) continue;
        if(p!=r) std::swap(a[p],a[r]);
        int pivot=a[r][j];
        for(int i=r+1;i<4;++i) for(int k=j+1;k<cols;++k) {
            int num=pivot*a[i][k]-a[i][j]*a[r][k];
            check(num%last==0);
            a[i][k]=num/last;
        }
        ++r;
        last=pivot;
    }
    return r;
}

int dimension() {
    // A through-pair keeps the sign and an edge reverses it. An odd
    // circuit forces zero. Each even circuit contributes one column.
    // Its signs sum to zero, so the last balance equation is redundant.
    int balance[4][10]={};
    int cols=0;
    std::uint64_t seen=0;
    for(int i=0;i<40;++i) if(!((seen>>i)&1)) {
        int row[5]={};
        int a=i, sign=1;
        do {
            const int b=partner[a];
            seen|=(std::uint64_t(1)<<a)|(std::uint64_t(1)<<b);
            row[a/8]+=sign;
            a=across[b];
            sign=-sign;
        } while(a!=i);
        if(sign==1) {
            check(cols<10);
            for(int r=0;r<4;++r) balance[r][cols]=row[r];
            ++cols;
        }
    }
    return cols-rank_q(balance,cols);
}

void set_pairing(int r,int i) {
    for(int k=0;k<8;++k) partner[8*r+k]=8*r+local[i][k];
}

// The image of a prefix stabilizer in one room is a subgroup of F2^4.
// Store one representative and orbit size for each local orbit.
const std::vector<Choice>& choices(unsigned bits) {
    auto it=cache.find(bits);
    if(it!=cache.end()) return it->second;
    auto& out=cache[bits];
    bool covered[105]={};
    for(int i=0;i<105;++i) if(!covered[i]) {
        int count=0;
        for(int m=0;m<16;++m) if((bits>>m)&1) {
            int j=move_id[i][m];
            if(!covered[j]) {covered[j]=true; ++count;}
        }
        check(count>0);
        out.push_back({i,count});
    }
    return out;
}

void visit(int r,const Group& stabilizer,int weight) {
    unsigned bits=0;
    for(int g:stabilizer) bits|=1u<<local_bits[r][g];
    Group next;
    for(const auto& c:choices(bits)) {
        set_pairing(r,c.index);
        int w=weight*c.factor;
        if(r==4) {
            int d=dimension();
            check(d>=0 && d<=6 && 1024%w==0);
            labeled[d]+=w;
            ++orbits[d];
        } else {
            next.clear();
            for(int g:stabilizer)
                if(move_id[c.index][local_bits[r][g]]==c.index) next.push_back(g);
            check(w*next.size()==1024);
            visit(r+1,next,w);
        }
    }
}

Count burnside() {
    Count sum=0;
    for(int g=0;g<1024;++g) {
        Count prod=1;
        for(int r=0;r<5;++r) {
            int fixed=0;
            for(int i=0;i<105;++i)
                fixed+=move_id[i][local_bits[r][g]]==i;
            prod*=fixed;
        }
        sum+=prod;
    }
    check(sum%1024==0);
    return sum/1024;
}

// Opposite copy-bits in each local pair recover the previous 24^5 family.
// Enumerate it without the symmetry reduction as an independent control.
void restricted(int r) {
    if(r==5) {
        int d=dimension();
        check(d>=0 && d<=6);
        ++subset[d];
        return;
    }
    for(int i:opposite) {
        set_pairing(r,i);
        restricted(r+1);
    }
}

int main() {
    prepare();
    Group whole;
    for(int g=0;g<1024;++g) whole.push_back(g);
    visit(0,whole,1);
    Count total=0,reps=0;
    for(int d=0;d<=6;++d) {total+=labeled[d];reps+=orbits[d];}
    check(total==105LL*105*105*105*105 && reps==burnside());
    restricted(0);
    check(subset==Histogram{7288860,621161,47427,4705,440,30,1});
    std::cout<<"d hidden labeled swap_orbits opposite_subset\n";
    for(int d=0;d<=6;++d)
        std::cout<<d<<" "<<25+d<<" "<<labeled[d]<<" "<<orbits[d]<<" "<<subset[d]<<"\n";
    std::cout<<"Labeled transition systems: "<<total<<"\nSwap orbits: "<<reps
             <<"\nBurnside orbits: "<<burnside()<<"\nOpposite subset agrees: yes\n";
}
