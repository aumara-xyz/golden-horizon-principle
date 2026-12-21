# Weil positivity on compact windows

**Peter Viviani** · Research preprint · 21 December 2026

**Explicit parity bounds, an obstruction to a Fourier cutoff, and recovery of prime weights**

### Abstract

We give a computer-assisted lower bound for the classical Weil quadratic form on functions supported in a symmetric interval. The calculation uses prime powers and the archimedean term alone. At half-width $L=(\log 7)/2$ it gives lower bounds $10^{-30}$ and $10^{-27}$ on the even and odd subspaces. At $L=7/10$ the corresponding bounds are $2\cdot10^{-13}$ and $10^{-10}$. Each pair also applies on every smaller window. A polynomial of degree 57 gives a separate obstruction. At the largest window, no increase in basis size can rescue the particular constant-floor comparison at cutoffs up to 560. At cutoff 800 the comparison succeeds. Finally, paired localized probes recover each visible prime-power weight from the form and explain exactly what finite support hides. In one example 32 noisy width samples recover the locations as well.

## 1. Results

Write $W_L$ for the form defined in Section 2, and $f_e,f_o$ for the even and odd parts of $f$. We use the additive coordinate $x=\log u$. Thus the support width is $2L$, and the support of the autocorrelation extends to distance $2L$.

**Theorem 1 (computer-assisted).** For each row below and every complex $f$ in the form domain supported in $[-L,L]$,

$$
W_L(f)\ \geq\ \mu_e\Vert f_e\Vert_2^2+\mu_o\Vert f_o\Vert_2^2 .
$$

| Half-width $L$ | Visible prime powers | $\mu_e$ | $\mu_o$ |
|---|---|---|---|
| $2/5$ | 2 | $10^{-4}$ | $9\cdot10^{-3}$ |
| $7/10$ | 2, 3, 4 | $2\cdot10^{-13}$ | $10^{-10}$ |
| $9/10$ | 2, 3, 4, 5 | $10^{-24}$ | $10^{-21}$ |
| $(\log 7)/2$ | 2, 3, 4, 5 | $10^{-30}$ | $10^{-27}$ |

**Corollary 2 (nested windows).** Each row remains valid for every positive half-width below it. Indeed, zero extension leaves the function on the real line, its Fourier transform, both parity norms and its correlation unchanged. Extra shifts in the larger window have zero overlap. In particular the second row resolves the gap at $7/10$ in the earlier calculation and covers the entire interval where only 2 contributes.

**Scope.** These are lower bounds, with no claim of sharpness or priority for the support range. They apply to all modes. The finite computations, analytic estimates and software assumptions are identified separately. The argument gives no derivation of the Riemann hypothesis.

<!-- page -->

## 2. The form and its arithmetic inputs

Extend $f$ by zero to the real line. Use the unitary Fourier transform $F$ and the real part of the correlation,

$$
F(t)=\frac{1}{\sqrt{2\pi}}\int_{-L}^{L} f(x)e^{-itx}\,dx,\qquad C_f(a)=\mathrm{Re}\int_{\mathbb R}\overline{f(x)}f(x+a)\,dx .
$$

Then $C_f(a)=\int_{\mathbb R}|F(t)|^2\cos(at)\,dt$. The domain consists of supported square-integrable functions with $\int_{\mathbb R}\log(2+|t|)|F(t)|^2\,dt<\infty$. In particular it includes polynomials restricted to the interval, since their Fourier transforms decay at least as $O(1/|t|)$.

For $n=p^k$ put $w_n=\log(p)/\sqrt n$ and $a_n=\log n$. All sums below run over the prime powers with $a_n<2L$. In particular the numerator at 4 is $\log 2$. An endpoint shift contributes zero. Set $\psi=\Gamma'/\Gamma$ and

$$
\alpha(t)=\mathrm{Re}\,\psi(1/4+it/2)-\log\pi,
$$

$$
\sigma(t)=\alpha(t)-2\sum_n w_n\cos(a_n t),\qquad b=2\sum_n w_n .
$$

With $u(x)=\cosh(x/2)$ and $v(x)=\sinh(x/2)$ on the support, the convention throughout this paper is

$$
W_L(f)=\int_{\mathbb R}\sigma(t)|F(t)|^2\,dt+2|\langle f,u\rangle|^2-2|\langle f,v\rangle|^2 .
$$

The opposite pole signs follow by expanding the two factors involving $e^{x/2}$ and $e^{-x/2}$ and taking the real part. The even multiplier and the parity of the pole vectors make the two sectors orthogonal for this form. The matrices are real symmetric, so the same bounds hold for the real and imaginary parts separately.

### Explicit formula and the status of the input

For smooth compactly supported real $f$, let $\rho=1/2+i\gamma_\rho$ range over nontrivial zeros with multiplicities. With $F$ extended to complex arguments, the explicit formula [1, 2] reads

$$
W_L(f)=2\pi\sum_{\rho} F(\gamma_\rho)\overline{F(\overline{\gamma_\rho})}.
$$

Indeed, the ordinary, nonunitary Fourier transform of the autocorrelation on the real line is $2\pi|F|^2$. The shifts in the explicit formula occur in pairs. If the critical-line statement is taken as input, each summand becomes a square modulus. That implication supplies a sign but no numerical lower bound of the size in Theorem 1.

<!-- page -->

## 3. A comparison that keeps the omitted modes

**Lemma 3.** The archimedean symbol $\alpha$ is even and strictly increasing on the nonnegative axis. For $T>0$ put $\beta_*(T)=\alpha(T)-b$. Replacing $\sigma$ by any constant $\beta\leq\beta_*(T)$ outside $[-T,T]$ gives a lower comparison form $R_{T,\beta}$.

**Proof.** The series [3] for $\mathrm{Re}\,\psi(x+iy)$ at $x=1/4$ is

$$
-\gamma+\sum_{m=0}^{\infty}\left(\frac{1}{m+1}-\frac{m+x}{(m+x)^2+y^2}\right).
$$

Each term increases with $y^2$. The shift sum has absolute value at most $b$. This proves both assertions. The two pole terms remain in the comparison.

### A polynomial approximation to the observed band

Let $V$ consist of polynomials of degree less than $K$ in a fixed parity sector on $[-L,L]$. Work in that sector and take $g$ perpendicular to $V$. Since the other parity is orthogonal automatically, $g$ annihilates every polynomial of degree less than $K$. Define

$$
\delta=4e^{3LT/4}2^{-K},\qquad A=\frac{2LT}{\pi}\delta^2,\qquad p=\frac{3(L/2)^K}{K!}.
$$

**Lemma 4.** The mass of the Fourier transform of $g$ in $[-T,T]$ is at most $A\Vert g\Vert_2^2$. Each pole vector has distance at most $p$ from the polynomials of its parity and degree less than $K$, for $L\leq 1$.

**Proof.** On the Bernstein ellipse $y=(z+z^{-1})/2$ with $|z|=2$, the imaginary part of $y$ has magnitude at most $3/4$. For real $|t|\leq T$, the function $e^{-iLty}$ therefore has modulus at most $e^{3LT/4}$ there. For a function analytic on and inside this ellipse with bound $M$, Cauchy's estimate on the Laurent coefficients in $z$ bounds its Chebyshev coefficients of positive index $j$ by $2M\,2^{-j}$. Summing the tail from $K$ gives a uniform error at most $4M\,2^{-K}$ on the real interval.

Apply this polynomial approximation with $y=x/L$. The polynomial integrates to zero against $g$. Cauchy–Schwarz gives $|\widehat g(t)|\leq\sqrt{L/\pi}\,\delta\Vert g\Vert_2$, which proves the mass bound. For the poles use the degree $K-1$ Taylor polynomial of $e^{x/2}$ and project to parity. The prefactor $\sqrt{2L}e^{L/2}$ is less than 3. The estimate treats every omitted mode at once.

<!-- page -->

## 4. From two finite tests to the full inequality

For the parameters below we check $\beta>0$, $\beta<\beta_*(T)$ and $|\sigma(t)-\beta|\leq12$ on the band. For the last test it suffices by Lemma 3 to enclose the two endpoints $\alpha(0)-b-\beta$ and $\alpha(T)+b-\beta$.

Let $R=R_{T,\beta}$, define $c=\beta-12A-2p^2$ and $d=12\sqrt A+6p$. For $h\in V$ and $g$ perpendicular to $V$, the associated sesquilinear form satisfies

$$
R(g)\geq c\Vert g\Vert_2^2,\qquad |R(h,g)|\leq d\Vert h\Vert_2\Vert g\Vert_2 .
$$

Indeed the constant multiplier gives no cross term. The band correction is bounded by Lemma 4 and Plancherel. In a fixed parity sector just one pole contributes. Its norm is less than 3 and its omitted part has norm at most $p$.

**Lemma 5 (residual test).** Let $D$ be the dimension of $V$ and $B$ the exact matrix of $R$ there in an orthonormal basis. Suppose that for the target $\mu>0$ the maximum absolute row sum of the residual below is less than $\mu/200$ for some real matrix $H$.

$$
B-(\mu+\mu/100)I-HH^{\mathsf T}
$$

Then $R(h)\geq(\mu+\mu/200)\Vert h\Vert_2^2$. If in addition $c>\mu$ and $(\mu/200)(c-\mu)>d^2$, the lower bound $\mu$ holds on the whole sector.

**Proof.** The exact residual is symmetric. Its absolute row sum bound controls its spectral norm. The product $HH^{\mathsf T}$ is positive semidefinite. Subtracting $\mu\Vert h+g\Vert_2^2$ now leaves at least

$$
\frac{\mu}{200}\Vert h\Vert_2^2-2d\Vert h\Vert_2\Vert g\Vert_2+(c-\mu)\Vert g\Vert_2^2 ,
$$

which is nonnegative by the determinant test. Thus a successful computation needs a verified residual. The accuracy of the method that proposes $H$ need not be assumed.

### Why a positive compression is insufficient

Taking an infimum over a polynomial subspace gives an upper bound on the infimum over all functions. Even exact positivity of that subspace permits a negative direction outside it. Lemmas 4 and 5 supply the missing two estimates, on the complement and its coupling to the subspace.


<!-- page -->

## 5. Computing the matrix with error bounds

Use $e_k(x)=\sqrt{(2k+1)/(2L)}\,P_k(x/L)$ for $0\leq k<K$, keeping just one parity at a time. Write $j_k$ for the spherical Bessel function. The plane-wave identity [3] gives

$$
F_k(t)=(-i)^k\sqrt{(2k+1)L/\pi}\,j_k(Lt).
$$

For that parity the matrix is $\beta I$ plus the integral of $(\sigma(t)-\beta)F_j(t)F_k(-t)$ over the band and a signed rank-one matrix $\pm2uu^{\mathsf T}$. Here the plus sign is even and the minus sign odd. In this paragraph $u_k$ denotes the appropriate pole coefficient. With $z=L/2$,

$$
u_k=\sqrt{2L(2k+1)}\frac{z^k}{(2k+1)!!}\,{}_0F_1(k+3/2\,;\,z^2/4).
$$

This follows by replacing the plane wave by $e^{x/2}$ and projecting to parity. The analogous series for $j_k(z)$ uses $-z^2/4$ and omits the leading square root. The code starts at orders $K,K-1$ and uses $j_{k-1}=(2k+1)j_k/z-j_{k+1}$ with ball arithmetic. Within one parity the real signs of the Fourier factors are $(-1)^{\lfloor k/2\rfloor}$ after dropping the common phase.

### A uniform quadrature allowance

By symmetry integrate on $[0,T]$ and double. Start with $[0,1]$. At subsequent left endpoints $a$ take width $\min(a,16,T-a)$. Map the ellipse of Lemma 4 affinely to each panel. Throughout it $|\mathrm{Im}\,t|\leq6$ and $|t|<810$ for $T\leq800$. On the first panel the former bound improves to $3/8$. On all others $\mathrm{Re}\,t\geq7/8$.

Continue the real part in $\alpha$ analytically by the average of the two digammas at $w=1/4\pm it/2$. On the first ellipse $\mathrm{Re}\,w\geq1/16$. On the others $|\mathrm{Im}\,w|\geq7/16$ and $\mathrm{Re}\,w\geq-11/4$. In particular, the ellipses avoid the poles. In the digamma series the first eight terms have modulus at most 17 each. For $m\geq8$, use $|m+w|\geq m/2$ and $|1-w|<410$. The sum of the remaining absolute values is at most $820/8$. Including Euler's constant gives $|\psi(w)|<250$.

<!-- page -->

## 6. The numerical certificate

The prime powers in our calculation are at most 5 and $b<5$. Hence $|\sigma(t)-\beta|<253+5\cdot5^6$ on the ellipses, including the comparison used in Section 7. By Cauchy–Schwarz, $|F_j(t)F_k(-t)|\leq(L/\pi)e^{2L|\mathrm{Im}\,t|}$. Since $L<1$, the product of these two bounds is less than $M=10^{10}$, independently of degree.

A $q$-node Gauss–Legendre rule integrates the degree $2q-1$ truncation exactly. The integral and the positive quadrature weights each have norm the panel width. Applying the coefficient estimate of Lemma 4 and summing both halves of the band gives the following absolute error per matrix entry.

$$
\epsilon=8TM\,2^{1-2q}.
$$

For $q=104$ this is less than $3.12\cdot10^{-49}$ in every run. The calculation encloses the nodal sum in Arb [4], chooses a trial factor by midpoint Cholesky, then recomputes the full residual in balls. It adds $D\epsilon$ to the largest upper row sum before testing Lemma 5. All displayed thresholds are exact decimals. The limits in the last two columns below are rounded outwards.

| $L$ | $T$ | $K$ | $\beta$ | $d$ below | Residual below, both sectors |
|---|---|---|---|---|---|
| $2/5$ | 32 | 64 | 0.64755 | $1.10\cdot10^{-13}$ | $1.72\cdot10^{-45}$ |
| $7/10$ | 160 | 180 | 0.28 | $8.01\cdot10^{-16}$ | $5.18\cdot10^{-45}$ |
| $9/10$ | 560 | 620 | 0.10 | $2.88\cdot10^{-20}$ | $9.12\cdot10^{-44}$ |
| $(\log 7)/2$ | 800 | 960 | 0.45 | $3.72\cdot10^{-33}$ | $1.96\cdot10^{-43}$ |

**Completion of the proof of Theorem 1.** The four tests give $c>\beta-10^{-8}$. In each row the smaller target in Theorem 1 has residual tolerance $\mu/200$ greater than the last column. Even with this smaller target the determinant test passes. The program tests both targets separately. Lemma 5 therefore holds for each parity and Lemma 3 transfers each inequality to $W_L$.

A second run used 112 nodes, maximum width 12 and ordinary and modified Bessel functions for the anchors and poles. All eight bounds passed again. These runs share a library, the block argument and much of the implementation. They are sensitivity checks within one certificate.

<!-- page -->

## 7. What goes wrong at a smaller cutoff

A weak estimate of the tail can fail even when its comparison form is positive. A second type of failure is more decisive. The comparison form itself may already have a negative direction.

**Proposition 6 (computer-assisted obstruction).** Take $L=(\log 7)/2$. For every $0<T\leq560$ and every $\beta\leq\alpha(T)-b$, the comparison $R_{T,\beta}$ has a negative direction among odd polynomials of degree at most 57. This statement concerns a specific choice of floor.

**Proof.** Define $U$ to retain the exact multiplier on $[-560,560]$ and use the constant $0.109$ outside it, keeping both poles. Ball evaluation gives

$$
0.10856<\alpha(560)-b<0.10857<0.109 .
$$

Thus $R_{T,\beta}\leq U$. On the extra band this follows from Lemma 3, and beyond it from monotonicity of $\alpha$. We do not need any ordering between $U$ and $W_L$.

For the first 29 odd Legendre indices, form the matrix of $U$ by Section 5. Use the leading 28 columns of a trial lower triangular Cholesky factor. Choose the last component of a vector $x$ to be 1 and solve backwards for approximate orthogonality to these columns. Freeze every component as a dyadic rational. The file results/obstruction.json gives the signed integer and binary exponent of each component in ascending odd degree.

Re-evaluating the quadratic form directly on that vector, with $f=\sum_{j=0}^{28} x_j e_{2j+1}$, gives

$$
-2.755\cdot10^{-24}<U(f)/\Vert f\Vert_2^2<-2.754\cdot10^{-24}.
$$

The additional allowance $29\epsilon$ is less than $6.32\cdot10^{-48}$. This proves the claim by the upper comparison. Theorem 1 gives $W_L(f)\geq10^{-27}\Vert f\Vert_2^2$ for this same vector.

### Interpretation

A larger basis at this cutoff cannot remove the vector. The change that matters here is retaining more of the actual Fourier multiplier. The proof at 800 gives a working cutoff, without locating the least one. A different pointwise envelope or a different comparison may behave differently. The earlier calculation at $7/10$ used only 48 degrees. At that width Section 6 succeeds with 180 degrees and cutoff 160.

<!-- page -->

## 8. What an observation can recover

A short window sees just a finite collection of prime powers. It is natural to ask whether the information about those that remain visible is itself ambiguous. We call the restricted observations a *shadow* only in this precise sense.

Let $S$ be a finite set of distinct offsets strictly between 0 and $2L$. Replace the arithmetic term by arbitrary real coefficients $w_a$. Write $B_L$ for the known archimedean and pole terms and put

$$
Q_w(f)=B_L(f)-2\sum_{a\in S}w_a C_f(a).
$$

**Proposition 7 (separating the shifts).** For each $a\in S$ there is a real, even, smooth unit vector $f_a$ supported in the window for which $B_L(f_a)-Q_w(f_a)=w_a$ simultaneously for every coefficient vector $w$.

**Proof.** Choose a real, even smooth bump $h$ of unit norm supported in $(-r,r)$. Choose $2r$ smaller than every spacing in $\{0,2L\}\cup S$. Put

$$
f_a(x)=\frac{h(x-a/2)+h(x+a/2)}{\sqrt{2}} .
$$

The translates are disjoint and fit strictly in the window. Expanding the autocorrelation gives

$$
C_{f_a}(s)=C_h(s)+\frac{1}{2}C_h(s-a)+\frac{1}{2}C_h(s+a).
$$

Since $C_h$ vanishes outside $(-2r,2r)$, the value at $s=a$ is $1/2$ and every other sample in $S$ vanishes. This proves the identity.

### Stability and an exact blind spot

A single error of size at most $\eta$ in a calibrated difference causes an error at most $\eta$ in its recovered coefficient. More generally, for two coefficient vectors,

$$
\max_{a\in S}|w_a-w'_a|\leq\sup_{\Vert f\Vert_2=1}|Q_w(f)-Q_{w'}(f)|\leq2\sum_{a\in S}|w_a-w'_a| .
$$

The supremum is over the form domain. The upper inequality follows from Cauchy–Schwarz. The lower one uses the probes. Every coefficient at distance at least $2L$ is invisible to every such observation. At the largest window this separates the weights of 2, 3, 4 and 5 exactly, but leaves 7 invisible even at equality. The statement presumes the visible offsets are given.

<!-- page -->

## 9. Removing the background and sharpening stability

One can recover an isolated weight in the limit without subtracting the known background. Hold $a$ fixed and scale the bump of Section 8 to radius $r$ while preserving its norm. Denote the sum and the difference of its two translates, each divided by $\sqrt{2}$, by $f_+$ and $f_-$. Then

$$
\lim_{r\to0}\frac{Q_w(f_-)-Q_w(f_+)}{2}=w_a .
$$

To see this, the difference of their correlations on the positive axis is $-C_h(s-a)$, supported within $2r$ of $a$ and bounded by 1. Gauss's digamma integral [3], with the substitution $u=2s$, gives the following identity for the difference of the archimedean terms on two smooth real unit vectors $g,f$.

$$
\int_{\mathbb R}\alpha(t)(|F_g(t)|^2-|F_f(t)|^2)\,dt
=-\int_0^\infty \frac{e^{s/2}}{\sinh s}(C_g(s)-C_f(s))\,ds .
$$

Here $F_g,F_f$ denote their Fourier transforms. Equal norms cancel the constant terms. The correlation difference is $O(s^2)$ at zero, so the subtraction is integrable there. One may first truncate Gauss's integral away from zero and infinity, then pass to the limit using smoothness and rapid Fourier decay. For our probes the absolute value of the right side is at most $4r$ times the maximum of the kernel on $[a-2r,a+2r]$. The two pole contributions are also $O(r)$ by Cauchy–Schwarz on sets of length at most $4r$. The remaining arithmetic difference is exactly $2w_a$.

### The sharp norm for a single shift

For $a>0$, let $T_a f$ be the average of the two translates by $\pm a$, restricted back to the window. If $m=\lceil2L/a\rceil$, then

$$
\Vert T_a\Vert=\cos\left(\frac{\pi}{m+1}\right).
$$

Indeed, group points by their residue modulo $a$. Integrating over the first strip of width $\min(a,2L)$ gives a direct integral of finite paths with half-weight edges. A path on $j$ vertices has eigenvalues $\cos(k\pi/(j+1))$, $1\leq k\leq j$, by the sine eigenvectors. The longest path off a null set has $m$ vertices, attained on a set of measure $2L-(m-1)a>0$. This proves sharpness. Thus each summand in the last upper bound of Section 8 may be multiplied by its own cosine factor.


<!-- page -->

## 9.1. Finding unknown offsets by changing one width

The probe in Section 8 takes the offset as input. Can a measurement reveal the location as well as the weight? A useful starting point is Suzuki's box identity and distributional derivative [14]. We derive the normalization here and then consider finite and noisy observations.

For $0<u\leq 2L$, use the unnormalized indicator of $[-u/2,u/2]$ and denote its form value by $Y(u)$. It belongs to our domain by Fourier decay. Its correlation at a positive shift $s$ is $(u-s)_+$, the positive part of $u-s$. In Suzuki's notation the arithmetic case gives $Y=2\Psi=-2g$. With $k(s)=e^{s/2}/\sinh s$, our convention gives

$$
B(u)=\alpha(0)u+\int_0^\infty k(s)\min(s,u)\,ds+16(\cosh(u/2)-1),
$$

$$
R(u)=\frac{B(u)-Y(u)}{2}=\sum_a w_a(u-a)_+ .
$$

Indeed, subtract the digamma integral at zero to obtain

$$
\alpha(t)-\alpha(0)=\int_0^\infty k(s)(1-\cos(st))\,ds .
$$

Tonelli's theorem applies to the nonnegative integrand after multiplication by the Fourier intensity. The box correlation then gives the minimum in the first formula. The even pole contributes $2(4\sinh(u/4))^2$, the odd pole zero. Differentiating twice in distributions on the open interval $(0,2L)$ gives

$$
Y''(u)=4\cosh(u/2)-k(u)-2\sum_a w_a\delta_a .
$$

Thus the location is a change in slope. The jump is minus twice the weight. A shift exactly at the right endpoint leaves no observed change in slope.

### A finite inverse with no list of locations

Sample $R$ at $jh$, $0\leq j\leq N$, setting $R(0)=0$ and $Nh\leq2L$. Suppose all offsets with nonzero weight lie strictly between $h$ and $(N-1)h$ and all gaps exceed $3h$. At the interior nodes take

$$
D_j=\frac{R((j+1)h)-2R(jh)+R((j-1)h)}{h}
=\sum_a w_a (1-|j-a/h|)_+ .
$$

Each offset contributes to one or two neighboring nodes. The spacing leaves at least one zero between groups. Within a group the triangular factors sum to 1 and their weighted average of the locations $jh$ is $a$. Thus the weight is the sum of the group and the offset is its first moment divided by that sum.

<!-- page -->

## 9.2. How much error the inverse tolerates

**Proposition 8.** Assume the sampled offsets satisfy the conditions of Section 9.1 and their weights are positive. With errors at most $\eta$ in each calibrated sample $R(jh)$, put $\epsilon_0=4\eta/h$. If every nonzero $D_j$ exceeds $2\epsilon_0$, keeping the measured differences strictly above $\epsilon_0$ preserves exactly the groups. For each recovered pair,

$$
|\widehat w-w|\leq 2\epsilon_0,\qquad
|\widehat a-a|\leq\frac{h\epsilon_0}{w-2\epsilon_0}.
$$

**Proof.** The absolute coefficients in the difference sum to $4/h$. The threshold therefore separates the two cases. A group has at most two errors, each at most $\epsilon_0$. Subtract $a$ times the estimated weight from the estimated first moment. For a two-node group the two distances to $a$ sum to $h$, giving the numerator bound. For a one-node group the location is unchanged.

### A reproducible example

Take $2L=\log 7$, $N=31$, $h=1/16$ and $\eta=1/6400$. Then $Nh<\log 7$ and $\epsilon_0=0.01$. Among the four visible shifts the minimum spacing is $\log(5/4)>3h$. All weights exceed $0.34$ and all eight positive differences exceed $0.044$. Thus every location error is below $0.002$, sufficient to recover the four integer labels by rounding the exponentials. Indeed $5(e^{0.002}-1)<1/2$.

| Recovered integer | Nodes | Measured location | Measured weight |
|---|---|---|---|
| 2 | 11, 12 | $1087/1568$ | $49/100$ |
| 3 | 17, 18 | $4465/4064$ | $127/200$ |
| 4 | 22, 23 | $771/556$ | $139/400$ |
| 5 | 25, 26 | $103/64$ | $18/25$ |

The table uses one quantization to multiples of $1/6400$. The program shadow.py encloses the inputs with rational bounds from 24 terms of the inverse hyperbolic tangent series and integer square roots. The decoder receives the calibrated samples. This checks recovery of data already used to produce the form. It does not independently discover primes or estimate an unknown background.

### Where the finite inverse fails

Within a single grid cell, unit weights at $13/64$ and $15/64$ give the same 32 samples as one weight of 2 at $14/64$. At each node the ramps are either all zero or all linear with the same total weight and first moment. Also, a shift very close to a node can violate the noise margin even when all shifts are well separated. The margin is a separate assumption.

<!-- page -->

## 10. A spectral reading of “numbers are shadows”

There are three different observations here. A family of quadratic measurements can identify arithmetic weights. A list of linear Fourier samples can identify a function. Intensities alone can lose information. Confusing the three leads to conclusions stronger than the mathematics.

### Linear samples and stability

Assume for this paragraph that the nontrivial zeros lie on the critical line. For real smooth compactly supported $f,g$ in one of the windows, the explicit formula applied to the difference and Theorem 1 imply

$$
2\pi\sum_\rho |F_f(\gamma_\rho)-F_g(\gamma_\rho)|^2\ \geq\ \min(\mu_e,\mu_o)\Vert f-g\Vert_2^2 .
$$

The full complex sample sequence therefore distinguishes these signals and bounds their distance. Any finite list of samples has an infinite-dimensional kernel on the same test space, since it imposes just finitely many real linear conditions. The lower bound applies to the full sequence.

### Equal intensities can hide different signals

Consider Bloom's pair of point sets [10],

$$
A=\{0,1,4,10,12,17\},\qquad B=\{0,1,8,11,13,17\}.
$$

Each list of positive differences consists of the integers 1 through 13, followed by 16 and 17, once each. Neither translation nor reflection turns one set into the other. Take $s=L/10$. At each $s(a-17/2)$, for $a$ in the chosen set, put a translate of the same even smooth bump of support radius less than $s/3$, positive in its interior. The resulting functions are distinct even up to translation or reflection, but have identical autocorrelations, by expansion over ordered differences.

Their Fourier intensities agree everywhere on the real axis. Their pole terms also agree because for real functions the combined pole term is $2\int_{\mathbb R} C_f(a)\cosh(a/2)\,da$. No choice of prime weights in Section 8 distinguishes the pair. This example requires no assumption about zeta zeros.

### Relation to the December reports

Sutherland reports checks of the Alpöge–Anonymous–Claude statements and of the separate OpenAI formalizations [11, 12]. The ULAM account [13] interprets arithmetic structures behind the former. The present use of “shadow” means a specified observation map, with an explicit account of what it loses. No identification with a shtuka is asserted. No external Lean development enters the numerical proof.

<!-- page -->

## 11. Comparison with previous work

The archimedean window was studied by Yoshida and by Connes and Consani [5]. The operator perspective is developed further in [6]. Zhu [7] gives a closely related Fourier comparison and Legendre reduction and reports a certified bound at $L=0.8$. Liu [8] and a separate research posting [9] report bounds on larger intervals. These are prior reports, with different verification and publication histories. Their certificates have not been audited here.

The purpose of this revision is to make a quantitative comparison test reproducible with a short program and to show exactly where it stops working. Neither the reduction to a finite matrix nor the idea of a finite support window is claimed as new. The cutoff obstruction in Section 7 and the probe identities in Sections 8 and 9 can be checked separately from the main calculation.

### Changes from the December 15 draft

The estimate at $2/5$ is reproduced with a new calculation. The earlier gap at $7/10$ is closed by a larger compression, a polynomial bound on the whole omitted space and an explicit residual test. The two larger windows and the degree-57 witness are additional calculations. Earlier floating fits for eigenvalue decay, experiments with altered weights, and approximate agreement with a truncated zero sum are omitted from the proof. The observation argument needs none of them.

### Verification boundary

The programs use Python 3.9.6 and python-flint 0.6.0 with Arb ball arithmetic. They use no zeta zero data. Source files, output intervals, a dyadic witness and reproduction instructions accompany this paper. The row bound is taken on the residual of the full matrix after forming the trial factor. The program rejects inconclusive inequalities. The printed limits in Section 6 summarize the tests. Rounding a displayed value and rerunning the inequalities on that value alone is insufficient.

The alternate run changes quadrature order, panel subdivision, anchors and pole evaluation. It shares arithmetic routines and mathematical conventions with the primary run. Independent reimplementation of the complete certificate and external mathematical review remain desirable. The earlier Lean checks of final rational inequalities for the smaller window do not verify the new computations.

**Authorship and methods.** Peter Viviani. AI assistants helped with research, drafting, numerical code, execution and critical review. This research preprint is offered for independent checking. The reported runs establish no claim of journal acceptance, formal verification of this paper or application outside the stated mathematical domain.

<!-- page -->

## References and verification records

[1] A. Weil. Sur les “formules explicites” de la théorie des nombres premiers. Communications du Séminaire Mathématique de l’Université de Lund, volume supplémentaire (1952), 252–265.

[2] E. Bombieri. Remarks on Weil’s quadratic functional in the theory of prime numbers, I. Rendiconti Lincei, Matematica e Applicazioni 11 (2000), 183–233.

[3] NIST Digital Library of Mathematical Functions. [Digamma series, 5.7.6](https://dlmf.nist.gov/5.7.E6), [Gauss integral, 5.9.12](https://dlmf.nist.gov/5.9.E12), and [spherical Bessel integrals, 10.54](https://dlmf.nist.gov/10.54).

[4] F. Johansson. Arb. Efficient arbitrary-precision midpoint-radius interval arithmetic. IEEE Transactions on Computers 66 (2017), 1281–1292. [Preprint](https://arxiv.org/abs/1611.02831).

[5] A. Connes and C. Consani. Weil positivity and trace formula, the archimedean place. [arXiv:2006.13771](https://arxiv.org/abs/2006.13771). See also H. Yoshida, On Hermitian forms attached to zeta functions, Advanced Studies in Pure Mathematics 21 (1992), 281–325.

[6] M. Suzuki. Weil’s quadratic form via the screw function. [arXiv:2606.09096v4](https://arxiv.org/abs/2606.09096v4). A. Connes, C. Consani and H. Moscovici. Zeta spectral triples. [arXiv:2511.22755](https://arxiv.org/abs/2511.22755).

[7] X. Zhu. Weil positivity in compact windows, a finite reduction, certified two-sided bounds, and a Landau–Widom decay law. [arXiv:2608.24827v2](https://arxiv.org/abs/2608.24827v2), 2 September 2026.

[8] V. Liu. Certified Weil Positivity Beyond the Unit Window. [Author’s manuscript record](https://www.alphaxiv.org/abs/2609.weil-positivity-riemann-zeta-bounds), September 2026.

[9] lihongmin. Cutoff-free positivity of localized Weil forms through the logarithm-of-11 threshold. [rStation, paper 45, version 2](https://rstation.ai/problems/riemann_hypothesis/papers/45/v2), 9 November 2026.

[10] G. S. Bloom. A counterexample to a theorem of S. Piccard. Journal of Combinatorial Theory, Series A 22 (1977), 378–379. [DOI record](https://doi.org/10.1016/0097-3165%2877%2990013-9).

[11] A. V. Sutherland. [Verification of the Alpöge–Anonymous–Claude Lean proofs](https://math.mit.edu/~drew/alpoge-anon-claude/), 16 December 2026. See also [checks of the rewritten release](https://math.mit.edu/~drew/abc-lean/).

[12] A. V. Sutherland. [The extended Riemann hypothesis, verification status](https://math.mit.edu/~drew/erh/), 14 December 2026. OpenAI math family 384.

[13] ULAM.AI. [Shtukas over Spec Z, definition, calculus and use](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf), 15 December 2026. Interpretive account of the formal source.

[14] M. Suzuki. Aspects of the screw function corresponding to the Riemann zeta-function. [arXiv:2206.03682](https://arxiv.org/abs/2206.03682), Sections 3.4 and 3.5.
