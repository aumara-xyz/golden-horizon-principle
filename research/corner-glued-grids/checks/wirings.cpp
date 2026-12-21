// Exhaustive census of labeled K5 wirings with a fixed plus matching.
// Build: c++ -O3 -std=c++17 wirings.cpp -o wirings
// Run: ./wirings
// The count is over wiring choices, with no quotient by isomorphism.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

using Counts = std::array<int, 7>;
using Vector = std::array<int, 6>;

void require(bool condition) {
    if (!condition) throw std::logic_error("verification failed");
}

// In room i, its four slots have labels j != i.
int slot(int i, int j) { return 4*i + j - (j>i); }
int plus_mate[20];
Vector flow[20] = {};
struct Perm {
    int chosen[5];  // chosen[j] = slot(i, permutation of j)
    bool forward;   // fixes every j < i
};
Perm choices[5][24];

void prepare() {
    for (int i=0; i<5; ++i) {
        std::array<int,4> labels{};
        int n=0;
        for (int j=0; j<5; ++j) if (j!=i) {
            plus_mate[slot(i,j)] = slot(j,i);
            labels[n++]=j;
        }
        int k=0;
        do {
            auto& p=choices[i][k++];
            p.forward=true;
            int z=0;
            for (int j=0; j<5; ++j) if (j!=i) {
                const int l=labels[z++];
                p.chosen[j]=slot(i,l);
                if (j<i && j!=l) p.forward=false;
            }
        } while(std::next_permutation(labels.begin(),labels.end()));
        require(k==24);
    }
    // Basis of balanced antisymmetric flows on K5. Assign an independent
    // value on each edge among 0..3. Complete it by the triangle with 4.
    int k=0;
    for (int i=0; i<4; ++i) for (int j=i+1; j<4; ++j,++k) {
        flow[slot(i,j)][k]=flow[slot(j,4)][k]=flow[slot(4,i)][k]=1;
        flow[slot(j,i)][k]=flow[slot(4,j)][k]=flow[slot(i,4)][k]=-1;
    }
    require(k==6);
}

// Bareiss elimination with row pivots and skipped zero columns.
// Updated entries are minors up to sign. Hadamard bounds their absolute
// values by 4^4 for the 4-row contraction and (2 sqrt(3))^6 for the
// 6-column flow test, so all integer operations fit easily in int64_t.
template<int N, int M>
int rank_q(int (&a)[N][M], int width=M) {
    int r=0, last=1;
    for (int j=0; j<width && r<N; ++j) {
        int p=r;
        while (p<N && a[p][j]==0) ++p;
        if (p==N) continue;
        if (p!=r) std::swap(a[p],a[r]);
        int pivot=a[r][j];
        for (int i=r+1; i<N; ++i) {
            for (int k=j+1; k<width; ++k) {
                const std::int64_t num=std::int64_t(pivot)*a[i][k]
                                     - std::int64_t(a[r][k])*a[i][j];
                require(num%last==0);
                a[i][k]=int(num/last);
            }
        }
        last=pivot;
        ++r;
    }
    return r;
}

int contracted(const int* minus_mate) {
    // The two perfect matchings make alternating even cycles, including
    // double edges. Assign alternating signs to each cycle. Column sums
    // of the five room balances vanish, so four room rows suffice.
    unsigned seen=0;
    int balance[4][10]={};
    int cycles=0;
    for (int a=0; a<20; ++a) if (!(seen&(1u<<a))) {
        int u=a;
        do {
            const int v=plus_mate[u];
            seen|=(1u<<u)|(1u<<v);
            if (u<16) ++balance[u/4][cycles];
            if (v<16) --balance[v/4][cycles];
            u=minus_mate[v];
        } while (u!=a);
        ++cycles;
    }
    return cycles-rank_q(balance,cycles);
}

int direct(const int* minus_mate) {
    // Independently impose the ten minus equations on the six flow
    // coordinates. No cycle decomposition is used here.
    int eq[10][6], row=0;
    for (int u=0; u<20; ++u) if (u<minus_mate[u]) {
        for (int k=0; k<6; ++k)
            eq[row][k]=flow[u][k]+flow[minus_mate[u]][k];
        ++row;
    }
    require(row==10);
    return 6-rank_q(eq);
}

Counts all{}, forward_only{};
const Perm* wiring[5];
void visit(int room, bool forward) {
    if (room<5) {
        for (const auto& p:choices[room]) {
            wiring[room]=&p;
            visit(room+1,forward && p.forward);
        }
        return;
    }
    int minus_mate[20];
    for (int i=0; i<5; ++i) for (int j=i+1; j<5; ++j) {
        const int u=wiring[i]->chosen[j], v=wiring[j]->chosen[i];
        minus_mate[u]=v;
        minus_mate[v]=u;
    }
    int d=contracted(minus_mate);
    require(0<=d && d<=6 && d==direct(minus_mate));
    ++all[d];
    if (forward) ++forward_only[d];
}

int main() {
    prepare();
    visit(0,true);
    // Coefficients of (t+1)^3 (t+2)^2 (t+3), ascending.
    Counts predicted{1};
    for (int c:{1,1,1,2,2,3}) {
        for (int j=6; j>0; --j) predicted[j]=predicted[j-1]+c*predicted[j];
        predicted[0]*=c;
    }
    int total=0, part=0;
    for (int d=0; d<=6; ++d) {
        total+=all[d];
        part+=forward_only[d];
    }
    require(total==24*24*24*24*24 && part==288 && predicted==forward_only);
    std::cout<<"d hidden all forward predicted_forward\n";
    for (int d=0; d<=6; ++d)
        std::cout<<d<<" "<<25+d<<" "<<all[d]<<" "<<forward_only[d]<<" "<<predicted[d]<<"\n";
    std::cout<<"Labeled wirings: "<<total<<"\nForward subset: "<<part
             <<"\nRank disagreements: 0\n";
}
