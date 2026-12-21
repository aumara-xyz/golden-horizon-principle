# Observability of corner-glued cubic grids

**Peter Viviani**    ·    21 December 2026    ·    Preprint

### Abstract

Consider the combinatorial Laplacian on copies of a $3\times3\times3$ grid with one common center and pairwise identified corners. We observe the center, the identified corners and the six face sums of each copy. For $n$ copies we prove that observations at times zero and one exhaust the information in these channels. The invisible space has dimension $5n+d$, where $d$ is the nullity of a signed matrix of circuit visits. We construct an optimal completion using $3n+d$ point sensors and $2n$ repeated readings, and characterize all optimal edge-midpoint schedules of this form. On the doubled graph of any connected 4-regular loopless multigraph, every integer $0\leq d\leq n+1$ occurs. For a simple 4-edge-connected base the upper endpoint requires antipodal pairing. In the five-cube compound this gives a unique maximizer among $105^5$ labeled transition systems. An exact count of successful schedules and a bounded-error calculation illustrate the distinction between uniqueness and stability.

## 1. Introduction

A sensor can fail for two different reasons. Its first reading may agree on distinct initial states that separate under evolution. Or the difference of the states may remain invisible forever. We study a family in which these two failures can be separated after one update, even though the state dimension grows without bound.

The motivating configuration consists of the five cubes inscribed in a regular dodecahedron. Subdivide each cube into a grid of 27 sites. The center is common, and each of the 20 outer vertices belongs to two cubes. The resulting graph has 111 sites. Reading the center, the corners and the 30 face sums gives 51 scalar values at each time. Arbitrarily many repetitions recover only 80 independent coordinates. Six of the 31 missing dimensions depend on the way opposite corners meet.

For a real symmetric update, spanning each eigenspace by projected sensors is the usual observability criterion [1, 2]. It does not say whether a prescribed set of face sums exhausts its information in two samples, or how many individual coordinates must be added to complete it.

The method is local. Two samples reduce the unknowns in a cube to two Laplacian eigenspaces. One sector is supported within individual cubes. The other contains a coupling through alternating values on circuits of an auxiliary multigraph. The same decomposition identifies which physical sites must be revisited. Sections 7 and 8 show how to vary the hidden dimension while keeping the room overlaps fixed. Section 12 places the results in the context of dynamical sampling and graph observability.

**Keywords.** Dynamical sampling, graph Laplacian, observability, transition systems, sensor placement.

<!-- page -->

## 2. Model and main statement

Let $D$ be a loopless 8-regular multigraph on $n$ labeled vertices, called rooms. In room $r$ put the grid $\{-1,0,1\}^3$ with edges between points at Euclidean distance one. Identify all centers. Assign the eight edge ends of room $r$ in $D$ bijectively to its eight corners, and for each edge of $D$ identify the corresponding corners. There are no other identifications. The assembled graph $X$ has

$$
|V(X)|=1+4n+6n+12n=22n+1,\qquad |E(X)|=54n .
$$

The summands count respectively the common center, shared corners, face centers and edge midpoints. A local edge midpoint has two nonzero coordinates. A face center has one. All spaces are real. Write $L$ for degree minus adjacency and $T=aI+bL$ with $b\ne0$. The observation matrix $C$ has a coordinate row at the center and each shared corner, and a row summing the nine sites on each of the six faces per room. The record of an initial state $x$ is $(CT^j x)_{j\geq0}$.

### 2.1. The circuit matrix

At each room the four pairs of opposite corners give a pairing of its eight incident edge ends, a transition system on $D$. Make an auxiliary graph $H$ with one vertex for each of these $4n$ pairs. Each shared corner joins its two local pairs by an edge. Every vertex of $H$ has degree two. Parallel edges form a circuit of length two.

On each even circuit $A$ of $H$ assign alternating signs to its vertices. Let $M$ have one row per room and one column per even circuit. Put

$$
M_{rA}=\sum_{v\in A,\ v\ \mathrm{in}\ r}\mathrm{sign}(v),\qquad
d=\dim\ker M .
$$

A repeated room contributes once per visit. Reversing a column sign leaves $d$ unchanged. Odd circuits supply no columns.

**Theorem 1 (two-time reduction).** Write $U_k=\ker C\cap\ker(L-kI)$. Then

$$
\bigcap_{j\geq0}\ker(CT^j)=\ker C\cap\ker(CL)=U_4\oplus U_6,
$$

$$
\dim U_4=3n+d,\qquad \dim U_6=2n .
$$

Consequently the rank of the record is $17n+1-d$. The statement holds for every local assignment of the corners, including assignments with odd circuits and repeated visits to a room.

<!-- page -->

## 3. Proof of Theorem 1

### 3.1. A six-by-twelve incidence matrix

Suppose $Cx=CTx=0$. Since $b\ne0$, also $CLx=0$. The shared sites of both $x$ and $Lx$ vanish. In a single room let $f$ be the six face-center entries and $e$ the twelve edge-midpoint entries of $x$. Write $B$ for the unsigned face versus edge-midpoint incidence matrix. Each row contains four ones and each column two. The face sums give $f+Be=0$.

A face center has degree five and an edge midpoint degree four. Using the vanishing shared entries we obtain

$$
(Lx)_f=5f-Be=6f,\qquad (Lx)_e=4e-B^{\mathsf T}f .
$$

Applying the face sums to $Lx$ now gives $(2I-BB^{\mathsf T})f=0$. The matrix $BB^{\mathsf T}$ has diagonal four and off-diagonal one exactly for faces on different axes. Subtracting the equations for opposite faces forces their values to agree. If these three common values are $p_1,p_2,p_3$, substitution gives $p_1+p_2+p_3=0$. Conversely these conditions suffice.

Put $e_6=-B^{\mathsf T}f/2$. Its value on the edge between axes $i,j$ is $p_k/2$ for the remaining axis $k$. The resulting field $(f,e_6)$ in this room, zero at all shared sites and elsewhere, has zero face sums. Its contributions to the Laplacian at the center and at each corner vanish because the three $p$ values sum to zero. The private equations give eigenvalue six. This produces two independent parameters per room.

### 3.2. The remaining edge space

Subtract all those fields. The remainder has zero face-center entries and edge values $e_4$ with $Be_4=0$. Its Laplacian vanishes at the shared sites, by subtraction, and equals four times the field on private sites. This proves the asserted decomposition because the two eigenvalues are distinct, and each summand invisible at time zero stays invisible under any power of $T$.

It also shows that all the eigenvalue-six vectors in the kernel are precisely the fields just constructed. It remains to count edge vectors with zero face sums whose corner contributions cancel.

<!-- page -->

## 4. From edges to circuits

Index axes cyclically by $1,2,3$. On edge type $ij$ with $(i,j)=(1,2),(2,3),(3,1)$ the two nonzero coordinates are $s,t\in\{-1,1\}$. Write each array of four edge values in the basis $1,s,t,st$.

Adding opposite face equations gives three relations among the three constants. Each pair of constants sums to zero, hence all vanish. Taking differences gives one constraint per axis, canceling its two linear coefficients. Thus the most general zero-face-sum array is

$$
e_{ij}(s,t)=b_i s-b_j t+c_{ij}st .
$$

The local variables $b_i$ are independent of the scalar $b$ in the evolution. At a corner $(x_1,x_2,x_3)$ the three incident edge values sum to

$$
q(x_1,x_2,x_3)=c_{12}x_1x_2+c_{23}x_2x_3+c_{31}x_3x_1 .
$$

The three linear terms cancel with their negatives. They contribute $3n$ free parameters globally. The products in the last display are constant on antipodal pairs. Their four rows of signs are

$$
(+,+,+),\quad (+,-,-),\quad (-,+,-),\quad (-,-,+).
$$

The columns are orthogonal of squared norm four and span the zero-sum subspace on these four pairs. Consequently the three $c$ coefficients are equivalent to an arbitrary assignment of four $q$ values summing to zero in each room.

**A pattern that a room cannot report.** In just one room set $b_1=1$ and all other coefficients to zero. On edge midpoints of types 12 and 31 the readings are $x_1$ and $-x_1$ respectively. The type 23 readings vanish. A face perpendicular to the first axis sees two positive and two negative readings. On every other face the two nonzero readings cancel. At each corner the two contributions cancel as well. This field and the zero field produce identical records at every time.

### 4.1. Gluing constraints

At each shared corner, cancellation requires the two incident $q$ values to sum to zero. Thus $q$ changes sign along edges of $H$. On an odd circuit it vanishes. On an even circuit it is a scalar multiple of the chosen alternating signs. The remaining room equations are exactly $Mz=0$ on the even-circuit amplitudes $z$. This proves $\dim U_4=3n+d$ and finishes Theorem 1.

**Example.** When every opposite pair is matched to both ends of an opposite pair in another room, every circuit of $H$ has length two. Its column has entries $+1,-1$. The room equations then describe ordinary conserved flows on the graph with one edge per doubled link. Longer circuits can produce columns that are zero or have repeated signed visits. Counting circuits alone would miss the rank term.

<!-- page -->

## 5. Completion by point sensors

We pay separately for distinct extra channels and for additional scalar readings. The center, shared corners and face sums at times zero and one are supplied. Each extra channel is a fixed linear functional. For the construction we allow only individual edge-midpoint coordinates.

**Theorem 2 (sharp completion).** Put $k=3n+d$. At least $k$ extra channels and $k+2n$ additional scalar readings are necessary, even with arbitrarily many available times. Both bounds can be attained simultaneously by reading $k$ edge midpoints at time zero and repeating $2n$ of them at time one.

For schedules of this form the following conditions are necessary and sufficient.

1. The initial $k$ point rows restricted to $U_4$ are a basis of its dual.
2. In every room exactly two sites are repeated and they have different edge types.

**Proof.** On $U_4$ every channel returns a scalar sequence proportional to its first value. Hence at least $\dim U_4$ distinct channels are required. On $U_4\oplus U_6$, dimension alone gives the reading bound.

By Theorem 1 it suffices to test injectivity on the invisible subspace. Let the extra rows at time zero be $S$, their repeated subset $R$, and write the residual state as $u+v$ with $u\in U_4$, $v\in U_6$. Set $\alpha=a+4b$ and $\beta=a+6b$. Subtracting $\alpha$ times the initial readings at the repeated sites gives

$$
RT(u+v)-\alpha R(u+v)=(\beta-\alpha)Rv .
$$

Here $\beta-\alpha=2b\ne0$. The first condition is necessary by restricting the measurements to $U_4$. Given it, any $v$ killed by $R$ can be canceled at time zero by a unique $u$. Thus injectivity is equivalent to $R$ being injective on $U_6$. There each room contributes a separate zero-sum triple $p$, and each midpoint reads one of its components divided by two. With exactly $2n$ repeats the second condition follows, and sufficiency follows by back substitution.

### 5.1. Why a basis can always be repeated this way

A set satisfying condition 1 must use at least two edge types in every room. Indeed a single type misses the private linear term on its absent axis. Choose any two distinct represented types in each room and repeat one site of each. It remains to exhibit a basis.

<!-- page -->

## 6. A constructive basis and a sharp time constant

In every room first select the sites

$$
P=(1,-1,0),\qquad Q=(0,1,-1),\qquad R_0=(-1,0,1).
$$

The restriction to the three linear coefficients in Section 4 gives $b_1+b_2,b_2+b_3,b_3+b_1$, a matrix of determinant two. On $U_4$ the average of a selected site and its antipode reads $-c_{ij}$. The map from $\ker M$ to all $3n$ quadratic coefficients is injective by Section 4. Choose $d$ independent coordinate rows of this map and add the corresponding antipodes. Vanishing on the resulting sites first forces every $c$ to vanish and then every $b_i$. This proves the outstanding existence claim in Theorem 2. One may always repeat $P,Q$ in each room.

### 6.1. Bounded errors on the hidden subspace

Assume that the visible component has been subtracted exactly. The initial schedule and repeat set are as in Theorem 2, but all repeats are taken at a common integer lag $t\geq1$. Assume $0<\beta<\alpha<1$ and separate bounds of magnitude $\eta$ on each additional scalar error. Errors can be adversarially coordinated.

**Proposition 3.** For estimating the $U_6$ component in sitewise maximum norm on this unbounded residual space, the minimax worst-case error is

$$
4\eta\,\frac{1+\alpha^t}{\alpha^t-\beta^t}.
$$

**Proof.** Subtract $\alpha^t$ times the repeated initial readings. Recover the two visible $p$ components in each room by division by $\beta^t-\alpha^t$ and multiplication by two. The third is their negative sum. Its error bound is twice the bound for either directly recovered component, yielding the displayed constant. Both errors can reach their maxima with equal signs. The noiseless residual measurement map is square and invertible by the same argument as Theorem 2. For any extremizing error vector, its inverse image and the negative of that image are two possible signals giving the same zero data with admissible errors. Their half-distance in the target component proves optimality even among nonlinear estimators.

For $T=I-L/64$ the ratio without $4\eta$ drops from 62 at lag 1 to approximately 9.096584 at lag 16. This is the unique integer minimum. Exact rational comparison through 34 suffices because the ratio exceeds $(16/15)^t$ and $(16/15)^{35}>9.10$. This calculation excludes error in the standard readings and makes no full-state stability claim.

<!-- page -->

## 7. Extremal invisibility at fixed overlaps

We first bound $d$ for every assembly. Then we show that the whole interval of possible values is attained on a large class of fixed room multigraphs.

**Lemma 4.** For each connected component of $D$ with $m$ rooms, its contribution to $d$ is at most $m+1$. If it contains an odd circuit of $H$, the upper bound improves to $m$.

**Proof.** Work on one component. Reducing the integer matrix $M$ modulo two cannot increase rank, so it suffices to bound its binary nullity. Form a bipartite multigraph with the rooms on the left and the circuits on the right. Each local opposite pair contributes one incidence. The graph is connected because each link of $D$ gives a path through a circuit vertex. Each room has degree four. An even circuit carries a binary variable. Merge all odd circuits, if any, to one vertex with value fixed at zero. Its degree is even since the total number of incidences is $4m$. All right degrees are now even.

Take an Euler tour of this connected multigraph. At a room the tour pairs its four incidences in two visits. Require equality of the two right-hand values across each visit. The sum of these two binary equations is the original room equation, so this costs at most one additional independent constraint per room. Along the tour all right-hand values are now equal. The remaining dimension is at most one, or zero if there is a fixed-zero vertex. Restoring the removed freedoms proves the bound.

### 7.1. Realizing every intermediate value

**Theorem 5.** Let $G$ be a connected loopless 4-regular multigraph with $n$ vertices. Fix $D=2G$ by doubling every edge. As the local pairings vary, the possible values of $d$ are exactly $0,1,\ldots,n+1$. If $G$ is simple and 4-edge-connected, only the pairing of the two copies of each edge at both endpoints attains $n+1$.

**Proof of attainability.** Label the two copies plus and minus. Each room has four slots, one per incident edge of $G$. Assign the plus ends to their own slots. Order the vertices so that every vertex except the last has a neighbor later in the order, for example by successively removing leaves of a spanning tree. At each vertex $i$ freely permute the minus ends of its $r_i$ forward edges among their slots. Keep all incoming minus ends in place. Every slot contains a plus and a minus end.

<!-- page -->

## 8. Counting and rigidity

The plus equations make the slot values a skew flow on $G$. At vertex $i$ the minus equations identify the outgoing values within each cycle of its permutation. If there are $k_i$ cycles, processing the vertices in order leaves $k_i$ free outgoing variables subject to one balance equation. The coefficients are the positive cycle lengths, so this equation is always solvable for one variable. Incoming values were fixed at earlier vertices. The last balance is automatic by skew symmetry. Thus

$$
d=\sum_{i<n}(k_i-1),\qquad
\sum_{i<n}(r_i-1)=2n-(n-1)=n+1 .
$$

The vertices here are numbered from 1 to $n$. Every cycle count from 1 to $r_i$ is available independently. Lemma 4 supplies the upper bound. In this ordered subfamily the generating polynomial counting labeled transition systems by $d$ is

$$
\prod_{i<n}\prod_{j=1}^{r_i-1}(z+j) .
$$

Indeed inserting a new symbol into a permutation on $j$ symbols either starts a cycle or uses one of $j$ insertion positions. This proves the formula, including the empty product at $r_i=1$.

### 8.1. Proof of uniqueness over all transition systems

Assume $G$ is simple and 4-edge-connected. Retain in a spanning subgraph $F$ each edge of $G$ whose two copies form a length-two circuit of $H$. Simplicity ensures that every such circuit comes from one doubled edge. Let $r$ be the number of removed edges and let $c$ count components of $F$, including isolated vertices.

There are $2n-r$ retained edges. Among the remaining $2r$ links, each even circuit uses at least four links. Hence $M$ has at most $2n-r+r/2$ columns. The length-two columns form an oriented incidence matrix of $F$, with rank $n-c$ by a spanning forest. It follows that

$$
d\leq n+c-r/2 .
$$

If $r>0$ and $c=1$, this is strictly below $n+1$. If $c>1$, each component cut in $G$ has size at least four. Counting crossing edges twice gives $2r\geq4c$ and hence $d\leq n$. Finally $r=0$ gives precisely the stated pairing, for which $M$ is the incidence matrix of $G$ and $d=2n-(n-1)$. This proves Theorem 5. Uniqueness refers to the matching of edge ends into opposite pairs, with no choice of spatial axes counted.

<!-- page -->

## 9. The five inscribed cubes

Write $\phi=(1+\sqrt{5})/2$. Take the eight sign choices of $(1,1,1)$ and the twelve cyclic permutations of $(0,\pm(\phi-1),\pm\phi)$, with independent signs. These 20 points form a regular dodecahedron. Among their four-element subsets, select those with all six pairwise dot products equal to $-1$. Their squared norms are three. Each selected set is a regular tetrahedron and adjoining its negatives gives a cube.

Exact enumeration in $\mathbb{Z}[\phi]$ gives ten tetrahedra paired into five cubes. Every two cubes share exactly two opposite corners. Doubled coordinates of the subdivided grids verify that all private sites remain distinct. This is the PENTORA example motivating the model. The room multigraph $D$ is $2K_5$, with the two copies of every edge paired. By Theorems 1 and 5,

$$
n=5,\qquad d=6,\qquad \dim U_4=21,\qquad \dim U_6=10 .
$$

The extra six dimensions have a concrete basis. Fix one vertex of $K_5$. Send one unit of flow around a triangle through that vertex and two of the remaining four. The six triangles give independent flows since each uses a different edge opposite the fixed vertex. They span by the dimension count. Section 4 lifts each flow to a field invisible on the prescribed channels. Each such field can be confined to three rooms.

### 9.1. A census with the labels fixed

Keep both links of every room pair labeled. A transition system is only a matching of the eight incident ends at each vertex. There are $7\cdot5\cdot3=105$ choices per vertex. The next table gives exhaustive integer counts. The last column uses the ordered construction of Section 7 with $r_i=4,3,2,1$.

| $d$ | Hidden dimension | All labeled systems | Link-swap orbits | Ordered |
|---|---|---|---|---|
| 0 | 25 | 12,443,933,568 | 15,494,084 | 12 |
| 1 | 26 | 315,345,200 | 652,836 | 52 |
| 2 | 27 | 3,477,456 | 34,306 | 91 |
| 3 | 28 | 57,520 | 3,895 | 82 |
| 4 | 29 | 1,820 | 420 | 40 |
| 5 | 30 | 60 | 30 | 10 |
| 6 | 31 | 1 | 1 | 1 |
| Total | | 12,762,815,625 | 16,185,572 | 288 |

The other transition systems are combinatorial controls. We do not assume they can be realized by regular cubes in Euclidean space. The maximizer leaves the most information invisible under $C$. It requires the largest number of additional sensors. Its uniqueness is analytic, independent of the census.

<!-- page -->

## 10. Reproducing the finite checks

**Counting transition systems.** The program transitions.cpp recursively pairs the first unmatched end at each room with each remaining end. The ten commuting swaps of parallel links act at both ends of a link, preserving $d$. At each room keep one representative per orbit under the stabilizer of the preceding room choices. Pass its stabilizer to the next room and multiply the running weight by the local orbit size. The orbit-stabilizer formula gives the full labeled weight at a leaf.

For each representative trace through local pairs and across links, changing sign only on a crossing. Drop odd circuits, accumulate signed room counts on the even circuits and eliminate over the rationals. The final room equation is redundant since every column sums to zero. This uses at most four rows of absolute row sum at most four. Bareiss elimination uses exact division. Minors are bounded by $4^4$ by Hadamard’s inequality. The sum of orbit weights is $105^5$. An independent orbit count averages over the 1,024 group elements the product of the five local fixed-pairing counts.

The program wirings.cpp restricts to the $24^5$ systems pairing each plus end with a minus end. It agrees with the restricted census by both circuit contraction and direct elimination on the six free circulations of $K_5$. The coefficients of $(z+1)^3(z+2)^2(z+3)$ give the last column of Section 9. All 288 values also match direct rank tests on the 111-site matrices. A rank lower bound modulo 1009 suffices here because Theorem 1 gives the matching upper bound.

### 10.1. A point schedule and a one-site failure

Use the local frames specified in geometry.py. Order the cubes by the lexicographic lists of their corner coordinates, using coefficient pairs for $a+b\phi$. In each cube the first corner is locally $(-1,-1,-1)$. Its three neighbors in sorted order define the positive axes. Number the rooms 0 through 4 in this implementation.

Read $P,Q,R_0$ in each room. Add their three antipodes in room 0, the antipodes of $P,Q$ in room 1 and the antipode of $P$ in room 2. Repeat $P,Q$ everywhere. Fraction-free rational elimination in certify.py gives the following ranks.

| Baseline now | Baseline twice | Plus 21 sites | Plus ten repeats | With one swap |
|---|---|---|---|---|
| 51 | 80 | 101 | 111 | 110 |

The last test replaces only the extra antipode of $P$ in room 2 by the antipode of $Q$. A separately selected basis in sites.py also attains full rank. Neither construction claims numerical optimality.

<!-- page -->

## 11. How rare is a successful placement?

Choose 21 distinct edge midpoints among 60, then ten of the 21 to repeat. Sets are unordered. We count the successful schedules using Theorem 2. The calculation includes all $2{,}816{,}248{,}812{,}780{,}363{,}760{,}800$ schedules by aggregation. The number that succeed is

$$
501{,}825{,}292{,}216{,}565{,}760 .
$$

**Local reduction.** A room must supply $3+s$ independent initial rows, $0\leq s\leq3$, because its edge readings factor through three linear and three quadratic coefficients. The linear columns must have rank three. For every eligible local set, eliminate the three linear columns. This leaves an $s$-dimensional row space on the quadratic coefficients. Weight it by the number of unordered pairs of selected sites of different types, the allowable repeat choices. Sum weights for equal row spaces.

| $s$ | Distinct local spaces | Total weight |
|---|---|---|
| 0 | 1 | 288 |
| 1 | 13 | 1,824 |
| 2 | 9 | 4,800 |
| 3 | 1 | 5,616 |

**Assembly.** Use the six flows on the edges among rooms 0 through 3 as free coordinates. Complete the flows to room 4 by conservation. The sign table in Section 4 gives each room’s $c$ as one quarter of its transpose times the four outgoing flows. Any ordering of the four opposite pairs is equivalent because cube symmetries realize every permutation of the four body diagonals. For example, the signed axis permutations have order 48 with kernel consisting of the identity and central inversion on the set of diagonals.

Pull back each local space to the six coordinates. Start with the zero space at weight one. At each room add its selected row space to the accumulated one. Discard the choice unless the dimensions add. For each resulting space sum the products of incoming and local weights. After five rooms keep dimension six. This counts every valid schedule once. The implementation groups permutations of room sizes by the symmetry of $K_5$.

The resulting probability is $0.00017818926$ to the displayed precision. Two hundred independent uniform trials therefore have probability about $0.965$ of producing no success at all. Such a failure on its own offers little evidence for a special placement rule.

<!-- page -->

## 12. Relation to earlier work and scope

Dynamical sampling characterizes recovery by spanning conditions on eigenspaces [1]. The role of multiplicities for network control is classical [2]. Grid eigenvectors, nodal tests and explicit control placements have been studied for single grids and related products [3, 4]. Space-time sampling for observability and noisy graph reconstruction are broader settings for the present problem [5, 6]. Cycle structure and odd-component corrections also appear in the visibility of resonances on metric graphs [7]. Our observation operator and vertex dynamics differ from the boundary map and metric Laplacian in that setting.

The question here is completion relative to prescribed point and face-sum rows on a quotient of several grids. The specific results are the two-time reduction to the signed room matrix, the range and rigidity under rewiring, and the simultaneous attainment of the channel and sample bounds by edge coordinates. The proofs do not depend on novelty of the underlying eigenspace criterion.

Changing the local grid, the edge weights, the observations or the update can change the invisible subspace. The combinatorial controls isolate a cost of the antipodal arrangement. An equivalent linear system in ordinary matrix coordinates has exactly the same observability. The analytic results in Sections 2–8 do not require numerical evidence. The finite enumerations in Sections 9–11 are computer-assisted.

**Reproducibility and disclosure.** The accompanying programs include the geometry, schedule counts, direct ranks and transition census. AI assistants contributed to the mathematical derivations, manuscript, code and checks. This manuscript is a preprint for independent review.

### References

[1] A. Aldroubi, C. Cabrelli, U. Molter and S. Tang. [Dynamical sampling](https://arxiv.org/abs/1409.8333). arXiv:1409.8333.

[2] Z. Yuan, C. Zhao, Z. Di, W. X. Wang and Y. C. Lai. [Exact controllability of complex networks](https://doi.org/10.1038/ncomms3447). Nature Communications 4, 2447 (2013).

[3] G. Notarstefano and G. Parlangeli. [Controllability and observability of grid graphs via reduction and symmetries](https://arxiv.org/abs/1203.0129). arXiv:1203.0129.

[4] T. Li, R. Zhang, Z. Liu, Z. Zou and X. Hu. [Controllability of networked multiagent systems based on linearized Turing’s model](https://arxiv.org/abs/2310.17363). arXiv:2310.17363.

[5] H. K. Mousavi, Q. Sun and N. Motee. [Space-time sampling for network observability](https://arxiv.org/abs/1811.01303). arXiv:1811.01303.

[6] A. Aldroubi, V. Bailey, I. Krishtal, B. Miller and A. Petrosyan. [Reconstructing graph signals from noisy dynamical samples](https://arxiv.org/abs/2411.12670). arXiv:2411.12670.

[7] C. Kühn and J. Rohleder. [Visibility of quantum graph spectrum from the vertices](https://arxiv.org/abs/1602.03394). arXiv:1602.03394.
