# Query complexity of testing small circuits over $\mathbb F_2$

Mathematical core of the note. The derivations were developed with AI assistance and checked by AI models of two different families. Part I and Part II are independent of each other and use two different circuit models.

## 0. Setting and results

### 0.1 Property testing

Functions are $f\colon \mathbb F_2^n\to\mathbb F_2$ (in Part II we also write them with values $\pm1$). The distance is $\mathrm{dist}(f,g)=\Pr_x[f(x)\ne g(x)]$ for uniform $x\in\mathbb F_2^n$, and $\mathrm{dist}(f,\mathcal C)=\min_{g\in\mathcal C}\mathrm{dist}(f,g)$. A function is $\varepsilon$-far from $\mathcal C$ if $\mathrm{dist}(f,\mathcal C)\ge\varepsilon$.

An $\varepsilon$-tester for a class $\mathcal C(n)$ is a randomized algorithm with query access to $f$. It accepts every $f\in\mathcal C(n)$ with probability at least $2/3$ and rejects every $f$ that is $\varepsilon$-far from $\mathcal C(n)$ with probability at least $2/3$ (two-sided error). It has one-sided error if it accepts every $f\in\mathcal C(n)$ with probability $1$. It is non-adaptive if its query points are chosen before any answer is seen. We count only queries; running time is not counted, and all upper bounds below are information-theoretic (they may enumerate all small circuits).

Logarithms are to base 2 unless written $\ln$.

### 0.2 The two circuit models

- **Part I ($B_2$ circuit size).** A circuit has gates of fan-in 2; every gate may compute any of the 16 functions $\mathbb F_2^2\to\mathbb F_2$; fan-out and depth are unrestricted; there is one output; the constants $0,1$ are free. $C(f)$ is the least number of gates of a circuit computing $f$ at every input. Every gate is charged, including XOR and negation; a projection $x_i$ and a constant have $C=0$, a negated literal has $C=1$. Put $\mathcal C_s(n)=\{f\colon\mathbb F_2^n\to\mathbb F_2 : C(f)\le s\}$.
- **Part II (multiplicative complexity).** An XOR–AND circuit is a sequence of AND gates $g_i=a_i\cdot b_i$ where $a_i,b_i$ are affine functions of the inputs and of $g_1,\dots,g_{i-1}$; the output is such an affine function. XOR and constants are free. $\mathrm{MC}(f)$ is the least number of AND gates. Put $\mathcal M_s(n)=\{f : \mathrm{MC}(f)\le s\}$.

### 0.3 Results

Part I (Sections 1–5):

- **Theorem A (observation capacity).** For $n\ge1$, $2\le q\le 2^n$, $0<\delta<1/2$ there is a single distribution $D$ on $\mathcal C_s(n)$ with $s=A_\delta\,(n+q/\log(q+2))$ such that every set of at most $q$ points sees a labelling distribution that is pointwise at least $(1-\delta)$ times uniform. This size is optimal up to constants.
- **Theorem B (lower bound).** For constant $\varepsilon\le1/4$, every adaptive two-sided $\varepsilon$-tester for $\mathcal C_s(n)$ makes more than $c_1 s\log(s+2)$ queries, whenever $s\ge s_0$ and $2^n\ge K s\log(s+2)$. This includes the range $s\ge n$.
- **Theorem C (upper bound).** Assuming Blais's junta-testing theorem, there is a one-sided adaptive $\varepsilon$-tester for $\mathcal C_s(n)$ with $O(s\log(s+2)/\varepsilon)$ queries, for all $n$ and $s\ge1$.
- **Corollary 1.** For constant $\varepsilon\in(0,1/4]$, $s\ge s_0$, $2^n\ge Ks\log(s+2)$: the adaptive query complexity (one-sided or two-sided) of testing $\mathcal C_s(n)$ is $\Theta_\varepsilon(s\log s)$, independent of $n$.

Part II (Sections 6–10):

- **Theorem T (upper bound).** $\mathcal M_s$ has a one-sided non-adaptive $\varepsilon$-tester with $O\big(((s+1)^2+(s+1)\log(2/\varepsilon))/\varepsilon\big)$ queries, for all $n$, $s\ge0$, $0<\varepsilon\le1/2$. Unconditional.
- **Theorem LB (lower bound).** Assuming the Sherstov–Storozhenko rank theorem, for $S\ge6$, $2^{-2S/3-2}\le\varepsilon\le1/4$, $n\ge8S$: every non-adaptive two-sided $\varepsilon$-tester for $\mathcal M_S(n)$ makes $\Omega(S^2/\varepsilon)$ queries, and every adaptive one makes $\Omega(S^2)$ queries. In that range the non-adaptive query complexity is $\Theta(S^2/\varepsilon)$.
- **Theorem LBad (adaptive lower bound).** For $S\ge24$, the same range of $\varepsilon$, and $n\ge8S+20$, every adaptive two-sided $\varepsilon$-tester for $\mathcal M_S(n)$ makes more than $S/(288\varepsilon)$ queries (unconditional). With Theorem LB: $\Omega(S^2+S/\varepsilon)$.

Section 11 compares the results with the literature. Section 12 lists what is not claimed.

### 0.4 External theorems used

The note uses two published theorems that it does not reprove.

- **Blais [Bla09, Theorem 1.1].** For every $k$ and $\eta>0$, $k$-juntas can be $\eta$-tested with $O(k/\eta+k\log k)$ queries; the algorithm has one-sided error (it always accepts $k$-juntas). The algorithm is adaptive (it uses binary search). Used only in Theorem C.
- **Sherstov–Storozhenko [SS24, Theorem 1.1].** There is an absolute constant $c>0$ such that for every finite field $\mathbb F$ and all integers with $\min\{n,m\}\ge R>r\ge0$, distinguishing $\mathrm{rk}(A+B)=r$ from $\mathrm{rk}(A+B)=R$ for $A,B\in\mathbb F^{n\times m}$ held by Alice and Bob needs at least $c(1+r^2\log|\mathbb F|)$ bits of communication, for quantum protocols with prior entanglement and error $1/4$; in particular for public-coin randomized protocols with error $1/4$. Used only in Theorem LB.

We checked the statements of both theorems against the original papers. We did not check their proofs.

## Part I. $B_2$ circuit size

## 1. Basic facts

**Lemma 1.1 (relevant variables).** If $C(f)\le s$ then $f$ depends on at most $s+1$ variables.

*Proof.* Take a minimal circuit with $g$ gates. If $g=0$, $f$ is a constant or a projection. Otherwise the part of the circuit from which the output is reachable is a connected graph with $g$ gate nodes and $k$ input nodes and at most $2g$ edges, so $2g\ge g+k-1$ and $k\le g+1\le s+1$. $\square$

**Lemma 1.2 (counting).** For $s\ge1$, $|\mathcal C_s(n)|\le(16(n+s+2)^2)^s\le 2^{6s\log(n+s+2)}$.

*Proof.* Every $f$ with $C(f)\le s$ is computed by a circuit with exactly $s$ gates whose output is the last gate (pad with gates that copy the output, or start with a gate computing a projection or constant). Each gate chooses one of 16 functions and two inputs among the $n$ inputs, at most $s$ earlier gates and 2 constants. Finally $16\le(n+s+2)^4$. $\square$

**Lemma 1.3 (padding).** Let $n_0\le n$ and $\tilde g(x_1,\dots,x_n)=g(x_1,\dots,x_{n_0})$. Then $C(\tilde g)=C(g)$ and $\mathrm{dist}(\tilde g,\mathcal C_s(n))=\mathrm{dist}(g,\mathcal C_s(n_0))$.

*Proof.* For $h\in\mathcal C_s(n)$ and an assignment $z$ to the last $n-n_0$ variables, the restriction $h_z$ lies in $\mathcal C_s(n_0)$, since constants are free. Then $\mathrm{dist}(\tilde g,h)=\mathbb E_z\,\mathrm{dist}(g,h_z)\ge\mathrm{dist}(g,\mathcal C_s(n_0))$. The other inequality holds because $\tilde h\in\mathcal C_s(n)$ for $h\in\mathcal C_s(n_0)$. $\square$

**Lemma 1.4 (Shannon–Lupanov [Lup58]).** There is an absolute constant $C_0$ such that every function of $d\ge1$ variables has $C\le C_0\,2^d/d$.

**Lemma 1.5 (far from small circuits).** If $s\ge2$, $n_0\le s$ and $N=2^{n_0}\ge100\,s\log(s+2)$, then a uniformly random $g\colon\mathbb F_2^{n_0}\to\mathbb F_2$ is $1/4$-far from $\mathcal C_s(n_0)$ with probability at least $0.99$.

*Proof.* By Lemma 1.2, $|\mathcal C_s(n_0)|\le2^{6s\log(2s+2)}\le2^{12s\log(s+2)}$. A Hamming ball of radius $N/4$ contains at most $2^{H(1/4)N}$ points, and $1-H(1/4)>0.18$. So the probability is at least $1-2^{12s\log(s+2)-0.18N}\ge1-2^{-6s\log(s+2)}>0.99$. $\square$

## 2. Theorem A: observation capacity

**Theorem A.** Let $n\ge1$, $2\le q\le2^n$, $0<\delta<1/2$. There are a constant $A_\delta$ depending only on $\delta$ and a distribution $D$ on functions $\mathbb F_2^n\to\mathbb F_2$ such that

1. every function in the support of $D$ has $C(f)\le A_\delta\,(n+q/\log(q+2))$;
2. for every set $X$ of $l\le q$ distinct points and every $y\in\mathbb F_2^X$, $\Pr_{f\sim D}[f|_X=y]\ge(1-\delta)2^{-l}$.

In particular, for every adaptive randomized algorithm that makes at most $q$ queries, the distribution of its transcript (and output) under $f\sim D$ and under a uniformly random function are within total variation distance $\delta$. Conversely, if a distribution supported on $\mathcal C_s(n)$ satisfies 2, then $s=\Omega_\delta(n+q/\log(q+2))-O(1)$; in fact $s\ge n/16+q/(48\log(q+2))$.

The distribution $D$ does not depend on $X$ or $y$.

### 2.1 Construction

Put $r=\min(n,\lceil\log(q^2/\delta)\rceil)$. If $r=n$, let $P$ be the identity; otherwise let $P\in\mathbb F_2^{r\times n}$ be uniform. Put $L=\lceil\log q\rceil\ge1$, $q_0=q$, $q_i=\lceil q/2^i\rceil$, $d_i=\lceil\log(8q_{i-1}i^2/\delta)\rceil\ (\ge5)$ and $M_i=2^{d_i}$ for $i=1,\dots,L$. Choose independently and uniformly linear maps $H_i\colon\mathbb F_2^r\to\mathbb F_2^{d_i}$, tables $T_i\colon\mathbb F_2^{d_i}\to\mathbb F_2$, and a bit $c$. Let

$$f(x)=c+\sum_{i=1}^L T_i(H_i(Px)).$$

### 2.2 The peeling event

Fix $X$ with $|X|=l$, $1\le l\le q$ (the case $l=0$ is trivial).

- $E_0$: $P$ is injective on $X$. If $r=n$ this always holds. Otherwise, for $x\ne x'$, $\Pr[P(x+x')=0]=2^{-r}\le\delta/q^2$, so $\Pr[\overline{E_0}]\le\binom l2\delta/q^2<\delta/2$.
- On $E_0$ let $R_0=P(X)$. For $i\ge1$ let $R_i$ be the set of points $u\in R_{i-1}$ that collide under $H_i$ with another point of $R_{i-1}$. Let $E_i=\{|R_i|\le q_i\}$.
- Fix $P,H_1,\dots,H_{i-1}$ inside $E_0\cap\dots\cap E_{i-1}$, so $m=|R_{i-1}|\le q_{i-1}$. Since $H_i$ is uniform linear and independent of the fixed data, two distinct points collide with probability $2^{-d_i}=1/M_i$. Hence $\mathbb E|R_i|\le m(m-1)/M_i<q_{i-1}\delta/(8i^2)$. Since $q_{i-1}\le2q_i$ and $|R_i|$ is an integer, Markov's inequality gives $\Pr[|R_i|>q_i]\le\mathbb E|R_i|/(q_i+1)<\delta/(4i^2)$.
- Summing, $\Pr[E_0\cap\dots\cap E_L]\ge1-\delta/2-(\delta/4)(\pi^2/6)>1-\delta$. Since $q_L=1$ and colliding points come in groups of at least two, $R_L=\emptyset$ on this event.

### 2.3 The rank lemma

Fix $(P,H_1,\dots,H_L)$ in the event above. The map from the free bits $u=(c,(T_i(z))_{i,z})$ to $(f(x))_{x\in X}$ is $\mathbb F_2$-linear; let $B$ be its matrix (rows indexed by $X$). Suppose a nonempty set $S$ of rows sums to zero. We show $S\subseteq R_i$ for all $i$ by induction. If $S\subseteq R_{i-1}$ and $x\in S\setminus R_i$, then no other point of $R_{i-1}$, in particular of $S$, lies in the bucket $(i,H_i(Px))$; the column of that bucket has exactly one 1 among the rows of $S$, a contradiction. So $S\subseteq R_L=\emptyset$, a contradiction. Hence $B$ has full row rank $l$, and $(f(x))_{x\in X}$ is exactly uniform on $\mathbb F_2^l$. Therefore

$$\Pr_D[f|_X=y]\ge\Pr[E_0\cap\dots\cap E_L]\cdot2^{-l}\ge(1-\delta)2^{-l}.$$

### 2.4 Circuit size

All gates are charged.

- **The map $P$.** If $r=n$ it is free. Otherwise split the $r$ rows into blocks of $b=\max(1,\lfloor\log(n+2)/2\rfloor)$ rows. In a block, group the input variables by their nonzero column pattern $v\in\mathbb F_2^{b}$, compute the parity of each group (at most $n-1$ XOR gates in all), and compute each row as the XOR of the group parities it needs (at most $2^{b-1}$ gates per row). A block costs at most $n+b2^{b-1}\le3n$, and there are at most $1+4r/\log(n+2)$ blocks. So $P$ costs $O(n(1+r/\log(n+2)))$. Here $r\le(3+\log(1/\delta))\log(q+2)$. If $q\le(n+2)^2$ this is $O_\delta(n)$. If $q>(n+2)^2$ then $n<\sqrt q$ and the cost is $O_\delta(\sqrt q\log(q+2))=O_\delta(q/\log(q+2))$.
- **The maps $H_i$.** At most $r\sum_i d_i=O_\delta(\log^3(q+2))=O_\delta(q/\log(q+2))$ XOR gates.
- **The tables $T_i$.** By Lemma 1.4, $T_i$ costs at most $C_0M_i/d_i$. For $i\le L$ we have $q_{i-1}\le2q/2^{i-1}$, so $M_i<64\,q\,i^2/(\delta2^i)$. For $i\le i_0=\lfloor(\log q)/2\rfloor$ we have $d_i\ge(\log q)/2+4\ge\log(q+2)/4$, so $\sum_{i\le i_0}M_i/d_i\le(256/\delta)\,(q/\log(q+2))\sum_{i\ge1}i^2/2^i=O_\delta(q/\log(q+2))$. For $i>i_0$ we have $2^i>\sqrt q$, so $\sum_{i>i_0}M_i=O_\delta(\sqrt q\log^3(q+2))=O_\delta(q/\log(q+2))$.
- **The output.** At most $L+1$ further gates.

The total is $O_\delta(n+q/\log(q+2))$.

### 2.5 Adaptive algorithms

Fix the internal randomness of an algorithm making at most $q$ queries; it becomes a decision tree. For a leaf $\tau$, let $X_\tau$ be the set of distinct points queried on the way and $y_\tau$ the answers. As events on functions, $\{\text{reach }\tau\}=\{f|_{X_\tau}=y_\tau\}$. Under a uniform function this has probability $2^{-|X_\tau|}$, and under $D$ at least $(1-\delta)$ times that. Hence

$$d_{TV}=1-\sum_\tau\min(p_D(\tau),p_U(\tau))\le1-(1-\delta)\sum_\tau p_U(\tau)=\delta.$$

Averaging over the internal randomness and post-processing do not increase the distance.

### 2.6 Optimality

Let a distribution supported on $\mathcal C_s(n)$ satisfy 2.

- $s\ge1$: on $X=\{0^n,1^n\}$ the labelling $(1,0)$ has positive probability, but no function in $\mathcal C_0(n)=\{0,1,x_1,\dots,x_n\}$ realizes it.
- For each $i$, on $X=\{0^n,e_i\}$ we get $\Pr[f(0^n)\ne f(e_i)]\ge(1-\delta)/2>1/4$. So the expected number of relevant variables exceeds $n/4$, and by Lemma 1.1 $s+1>n/4$; with $s\ge1$ this gives $s\ge n/8$.
- On a set $X$ of size $q$ all $2^q$ labellings have positive probability, so $2^q\le|\mathcal C_s(n)|\le2^{6s\log(n+s+2)}$. If $s\ge q$ the bound $s\ge q/(24\log(q+2))$ is clear. If $s<q$ then $n+s+2<11q<(q+2)^4$, so $q<24s\log(q+2)$.

Combining, $s\ge\max(n/8,\ q/(24\log(q+2)))\ge n/16+q/(48\log(q+2))$. $\square$

## 3. Theorem B: lower bound

**Theorem B.** There are absolute constants $s_0,K,c_1>0$ such that the following holds for $0<\varepsilon\le1/4$, $s\ge s_0$ and $2^n\ge Ks\log(s+2)$.

1. Every adaptive randomized algorithm that accepts every $f\in\mathcal C_s(n)$ with probability at least $2/3$ and rejects every $f$ that is $\varepsilon$-far from $\mathcal C_s(n)$ with probability at least $2/3$ makes more than $c_1s\log(s+2)$ queries.
2. If moreover $s\ge2A_{1/12}\,n$, the same bound holds for every algorithm that accepts every $f\in\mathcal C_s(n)$ with probability at least $2/3$ and rejects a uniformly random function on $\mathbb F_2^n$ with probability at least $1/2$.

*Proof of 1.* Let $\delta=1/12$, $A=A_{1/12}\ge1$, $c_1=1/(4A)$, $K=100$, $n_0=\min(n,\lfloor s/(2A)\rfloor)$ and $q=\lfloor c_1s\log(s+2)\rfloor$. For $s\ge s_0$ (a large absolute constant):

- $2^{n_0}\ge100\,s\log(s+2)$: if $n_0=n$ by assumption, otherwise because $s$ is large. In particular $2\le q\le2^{n_0}$.
- $\log(q+2)\ge\frac12\log(s+2)$, so $q/\log(q+2)\le2c_1s=s/(2A)$, and $A(n_0+q/\log(q+2))\le s$. So Theorem A on $n_0$ variables gives a distribution $D$ on $\mathcal C_s(n_0)$.
- By Lemma 1.5, a uniform $g$ on $n_0$ variables is $1/4$-far, hence $\varepsilon$-far, from $\mathcal C_s(n_0)$ with probability at least $0.99$.

Extend functions on $n_0$ variables to $n$ variables by padding (Lemma 1.3); this preserves membership in $\mathcal C_s$ and the distance. A tester for $\mathcal C_s(n)$ with at most $q$ queries gives an algorithm on $n_0$-variable oracles with at most $q$ queries (project each query point). It accepts $D$-functions with probability at least $2/3$ and uniform functions with probability at most $0.99\cdot\frac13+0.01<0.35$. The gap exceeds $1/12$, contradicting Theorem A. $\square$

*Proof of 2.* With $s\ge2An$ apply Theorem A directly on $n$ variables, with the same $q$: $A(n+q/\log(q+2))\le s/2+s/2$. The algorithm accepts $D$-functions with probability at least $2/3$ and uniform functions with probability at most $1/2$; the gap $1/6>1/12$ contradicts Theorem A. $\square$

**Remark 3.1 (the hypothesis $s\ge2An$ in part 2 is needed).** Let $s\ge1$ and $n\ge3(s+1)$. Choose a uniformly random set $T\subseteq[n]$ of size $m=\lfloor n/(3(s+1))\rfloor\ge1$, query $f(0^n)$ and $f(1_T)$, and accept if and only if they are equal. If $f\in\mathcal C_s(n)$, then $T$ misses all of the at most $s+1$ relevant variables with probability at least $1-(s+1)m/n\ge2/3$, and then $f(0^n)=f(1_T)$. A uniformly random function is rejected with probability exactly $1/2$. So two queries suffice for the task of part 2 when $n\ge3(s+1)$. The padded distribution of part 1 is a junta on $n_0$ variables, not a uniformly random function on $n$ variables; this is why part 1 needs no such hypothesis.

## 4. Theorem C: upper bound

**Theorem C.** Assume Blais's theorem (Section 0.4). For $s\ge1$, $\varepsilon>0$ and $n\ge1$ there is a one-sided adaptive $\varepsilon$-tester for $\mathcal C_s(n)$ with $O(s\log(s+2)/\varepsilon)$ queries. If $n\le s^{C}$ for a constant $C$, a one-sided non-adaptive tester with $O_C(s\log(s+2)/\varepsilon)$ queries exists without using Blais's theorem.

*Proof.* If $\varepsilon>1/2$, no function is $\varepsilon$-far ($0,1\in\mathcal C_s(n)$), and the tester that always accepts works. Let $0<\varepsilon\le1/2$, $k=s+1$, $\eta=\varepsilon/100$.

*Stage 1.* Run Blais's one-sided $k$-junta tester with parameter $\eta$ five times independently; reject if any run rejects. By Lemma 1.1 every $f\in\mathcal C_s(n)$ is a $k$-junta and passes. A function $\eta$-far from all $k$-juntas is rejected with probability at least $1-3^{-5}$. Queries: $O(k/\eta+k\log k)=O(s\log(s+2)/\varepsilon)$.

*Stage 2.* Let $R=\lceil100k^2\rceil$. If $n\le R$ put $N=n$ and $f'=f$. Otherwise choose a uniform map $h\colon[n]\to[R]$ and a uniform $b\in\mathbb F_2^n$, put $N=R$ and $f'(y)=f(y_{h(1)}+b_1,\dots,y_{h(n)}+b_n)$. One query to $f'$ costs one query to $f$.

- Completeness. Let $f\in\mathcal C_s(n)$. If $C(f)\ge1$, take an optimal circuit, replace each input $x_i$ by $y_{h(i)}$, and absorb the negation $b_i$ into the truth table of each gate reading $x_i$ (all 16 gate functions are allowed); a gate whose two inputs become the same wire is still a gate. So $C(f')\le C(f)$. If $C(f)=0$, then $f'$ is a constant or a literal $y_j$ or $y_j+1$, and $C(f')\le1\le s$. (This is where $s\ge1$ is used.)
- Soundness. Let $f$ be $\varepsilon$-far from $\mathcal C_s(n)$ and $\mathrm{dist}(f,g)<\eta$ for a $k$-junta $g$ with relevant set $J$. With probability at least $1-\binom k2/R\ge0.995$, $h$ is injective on $J$. Then $\mathrm{dist}(g',\mathcal C_s(R))\ge\mathrm{dist}(g,\mathcal C_s(n))\ge\varepsilon-\eta$: for $\psi\in\mathcal C_s(R)$, fix the coordinates outside $h(J)$ to the best constants (this does not increase the size or the distance), substitute $y_{h(i)}=x_i+b_i$ for $i\in J$, and absorb the negations as above; this gives $\varphi\in\mathcal C_s(n)$ with $\mathrm{dist}(g,\varphi)\le\mathrm{dist}(g',\psi)$. For each fixed $h$ and $y$, the point $(y_{h(i)}+b_i)_i$ is uniform when $b$ is uniform, so $\mathbb E_{h,b}\,\mathrm{dist}(f',g')=\mathrm{dist}(f,g)<\eta$, and $\Pr[\mathrm{dist}(f',g')\ge\varepsilon/4]<0.04$. So with probability more than $0.955$, $\mathrm{dist}(f',\mathcal C_s(N))>\varepsilon-\varepsilon/100-\varepsilon/4>\varepsilon/2$.

*Stage 3.* Query $f'$ at $t=\lceil(2/\varepsilon)(\ln|\mathcal C_s(N)|+\ln 23)\rceil$ independent uniform points and accept if some function in $\mathcal C_s(N)$ agrees with all answers. Since $N\le100(s+1)^2+1$, Lemma 1.2 gives $\ln|\mathcal C_s(N)|=O(s\log(s+2))$, so $t=O(s\log(s+2)/\varepsilon)$. If $f'$ is $\varepsilon/2$-far, a fixed candidate survives with probability at most $e^{-\varepsilon t/2}$, so a false acceptance has probability at most $1/23<0.045$.

Members of $\mathcal C_s(n)$ pass all stages with probability $1$. A function $\varepsilon$-far from $\mathcal C_s(n)$ is rejected by stage 1 with probability more than $0.99$ if it is $\eta$-far from $k$-juntas, and otherwise by stages 2–3 with probability more than $0.955-0.045=0.91$.

For the non-adaptive statement, sample $t=\lceil(\ln|\mathcal C_s(n)|+\ln3)/\varepsilon\rceil$ uniform points of $f$ directly and accept if some function of $\mathcal C_s(n)$ agrees; by Lemma 1.2, $t=O_C(s\log(s+2)/\varepsilon)$ when $n\le s^C$. $\square$

## 5. Corollaries

**Corollary 1.** Fix $0<\varepsilon\le1/4$. For $s\ge s_0$ and $2^n\ge Ks\log(s+2)$, the query complexity of $\varepsilon$-testing $\mathcal C_s(n)$ is $\Theta_\varepsilon(s\log s)$ for adaptive two-sided testers and for adaptive one-sided testers, independent of $n$ (the upper bound assumes Blais's theorem).

*Proof.* Theorem B part 1 and Theorem C. $\square$

**Corollary 2 (point-sample certificates).** Let $A=A_{1/4}$. There are absolute constants $c,s_0>0$ such that for $s\ge\max(s_0,2An)$ every partial function on at most $\min(2^n,c\,s\log(s+2))$ points of $\mathbb F_2^n$ extends to a function in $\mathcal C_s(n)$. So a proof of $C(f)>s$ of the form "these labelled points are inconsistent with every circuit of size $s$" needs $\Omega(s\log s)$ points. Moreover, for a constant $\gamma>0$, if $s\ge2A_{\gamma/2}\,n$, $s\ge s_0(\gamma)$ and $2^n\ge Ks\log(s+2)$, every point-query procedure that accepts every function of $\mathcal C_s(n)$ with probability at least $p$ and accepts a uniformly random function with probability at most $p-\gamma$ makes $\Omega_\gamma(s\log s)$ queries.

*Proof.* For the first statement take $q=\min(2^n,\lfloor s\log(s+2)/(4A)\rfloor)$ (if $q\le1$ the claim is trivial since constants are free). For $s\ge s_0$, $q/\log(q+2)\le s/(2A)$ (if $q\ge\sqrt s$ then $\log(q+2)\ge\frac12\log(s+2)$; otherwise $q<\sqrt s\le s/(2A)$), so Theorem A with $\delta=1/4$ gives a distribution on $\mathcal C_s(n)$ in which every labelling of a $q$-set has positive probability. The second statement is the proof of Theorem B part 2 with $\delta=\gamma/2$. $\square$

Remark 3.1 shows that the second statement fails without a hypothesis of the form $s\ge Cn$. The existence part of the first statement is a form of the classical bound for partial functions [ACR97]; it is not new.

## Part II. Multiplicative complexity

In Part II functions take values $\pm1$ and $\hat f(\alpha)=\mathbb E_x f(x)(-1)^{\alpha\cdot x}$. By Parseval, $\mu_f(\alpha)=\hat f(\alpha)^2$ is a probability distribution on $\mathbb F_2^n$. For a subspace $U$, $\mu_f(U)=\sum_{\alpha\in U}\mu_f(\alpha)$. $\mathcal D_k(n)$ is the set of functions whose Fourier support lies in a subspace of dimension at most $k$.

## 6. Basic facts

**Lemma 6.1.** (a) $\mathcal M_s(n)\subseteq\mathcal D_{2s+1}(n)$. (b) $\mathcal M_s$ is closed under affine pullbacks $x\mapsto Ay+c$ for every $A\in\mathbb F_2^{n\times d}$, $c\in\mathbb F_2^n$ (any $d$). (c) $|\mathcal M_s(d)|\le2^{s^2+(2d+2)s+d+1}$.

*Proof.* (a) In a circuit with $k\le s$ AND gates, let $\ell_1,\dots,\ell_{2k+1}$ be the parts depending on $x$ of the $2k$ gate inputs and of the output. By induction every gate is a function of $\ell_1(x),\dots,\ell_{2k+1}(x)$, so $f(x)=F(Lx)$ for a matrix $L$ with $2k+1$ rows, and the Fourier support of $f$ lies in the row space of $L$. (b) Substitution does not change the AND gates. (c) Use exactly $s$ AND gates. Gate $i$ has two inputs, each an affine function of $d+i-1$ variables ($2^{d+i}$ choices); the output is an affine function of $d+s$ variables. The exponent is $\sum_{i=1}^s2(d+i)+d+s+1=s^2+(2d+2)s+d+1$. $\square$

**Random affine restrictions.** For $X\in\mathbb F_2^{d\times n}$ and $b\in\mathbb F_2^n$ uniform, put $f_R(u)=f(X^Tu+b)$ for $u\in\mathbb F_2^d$ (no relation between $d$ and $n$ is assumed). Then $\hat f_R(t)=\sum_{\alpha:X\alpha=t}\hat f(\alpha)(-1)^{b\cdot\alpha}$. The push-forward of $\mu$ under $X$ is $\mu_X$.

**Lemma 6.2 (fourth moment).** For real-valued $h$ on $\mathbb F_2^n$, with $S_2=\sum\hat h^2$ and $S_4=\sum\hat h^4$,

$$\mathbb E_{X,b}\Big[\sum_t\hat h_R(t)^4\Big]\le S_4+3\cdot2^{-d}S_2^2+2^{-2d}\,\mathbb E_x[h(x)^4].$$

*Proof.* Averaging over $b$ keeps the quadruples $\alpha_1+\alpha_2+\alpha_3+\alpha_4=0$, weighted by $\Pr[X(\alpha_1+\alpha_2)=X(\alpha_1+\alpha_3)=0]=2^{-d\,j}$ where $j=\dim\mathrm{span}(\alpha_1+\alpha_2,\alpha_1+\alpha_3)$. The case $j=0$ gives $S_4$. The case $j=1$ consists of three pairings with distinct values and gives $3\cdot2^{-d}(S_2^2-S_4)$. Since the sum over all quadruples is $\mathbb E h^4$, the case $j=2$ gives $2^{-2d}(\mathbb E h^4-S_4-3(S_2^2-S_4))$. The total is the right-hand side minus $(3\cdot2^{-d}-2\cdot2^{-2d})S_4+3\cdot2^{-2d}S_2^2\ge0$. $\square$

**Lemma 6.3 (tail).** Let $f$ be $\pm1$-valued, $0<\eta\le1/16$, $\tau=\eta^2/32$, $H=\{\alpha:|\hat f(\alpha)|>\tau\}$ and $h=f-\sum_{\alpha\in H}\hat f(\alpha)\chi_\alpha$. If $d\ge\lceil4\log(1/\eta)\rceil+12$, then $\Pr_{X,b}[\max_t|\hat h_R(t)|>\eta]<0.0018$. Also $|H|<\tau^{-2}$.

*Proof.* $|H|<\tau^{-2}$ by Parseval. $S_2(h)\le1$, $S_4(h)\le\tau^2S_2\le\tau^2$, and $\|h\|_\infty\le1+\sum_{\alpha\in H}|\hat f(\alpha)|\le1+|H|^{1/2}<1+1/\tau$, so $\mathbb E h^4\le(1+1/\tau)^2$. By Lemma 6.2 and Markov's inequality applied to $\sum_t\hat h_R(t)^4>\eta^4$, the probability is at most $1/1024+3/4096+(\eta^2+32)^2/2^{24}<29761/2^{24}<0.0018$. $\square$

## 7. The compression lemma

For a distribution $\mu$ on $\mathbb F_2^n$ put $m_k(\mu)=\max\{\mu(U):\dim U\le k\}$.

**Lemma 7.1 (compression, multiplicative form).** Let $k\ge1$, $0<\rho\le1/4$, $m_k(\mu)\le1-2\rho$, $M=\lceil256(k+1)\ln(16/\rho)/\rho^2\rceil$, $\Lambda=\log(eM/k)$, and let $d\ge\max(2k+8,\ k+2\Lambda+8)$ be an integer. For uniform $X\in\mathbb F_2^{d\times n}$, with probability at least $0.995$ every subspace $W\subseteq\mathbb F_2^d$ of dimension at most $k$ has $\mu_X(W)\le1-\rho/2$. For $k=0$ and $d\ge\log(1/\rho)+8$ the same holds with probability at least $1-2^{-8}$.

*Proof.* For $k=0$: $\mathbb E[\mu_X(\{0\})-\mu(0)]\le2^{-d}$ and an excess of at least $1.5\rho$ is needed; use Markov. Let $k\ge1$ and $\beta=\rho/2$. Draw samples $s_1,\dots,s_M$ from $\mu$, independent of each other and of $X$. Write $\hat\mu(U)$ and $\hat\mu_X(W)$ for the empirical fractions.

- $E_1$: every $U$ of dimension at most $k$ contains at most $(1-1.75\rho)M$ samples. For $J\subseteq[M]$ with $|J|\le k$ let $U_J=\mathrm{span}\{s_j:j\in J\}$; given the samples in $J$, the count of other samples in $U_J$ is binomial, and Hoeffding's inequality bounds the probability that it exceeds $(M-|J|)(\mu(U_J)+\beta/4)$ by $e^{-(M-k)\beta^2/8}$. A union bound over $J$ gives failure probability $p_1\le\sum_{j\le k}\binom Mj e^{-(M-k)\beta^2/8}$. On the good event, for any $U$ of dimension at most $k$, take $J$ indexing a basis of the span of the samples in $U$; then $\hat\mu(U)\le k/M+\mu(U_J)+\beta/4\le m_k(\mu)+\beta/2$ (since $M\ge4k/\beta$), which is at most $1-1.75\rho$.
- $E_2$: let $W^\star=W^\star(X)$ maximize $\mu_X(W)$ (a function of $X$ only). The points $Xs_i$ are i.i.d. from $\mu_X$, so $\hat\mu_X(W^\star)\ge\mu_X(W^\star)-\rho/4$ fails with probability $p_2\le e^{-M\beta^2/2}$.
- Let $\mathcal F$ be the family of subspaces $V\subseteq\mathbb F_2^n$ containing more than $(1-0.75\rho)M$ samples. On $E_1$, two members of $\mathcal F$ share more than $(1-1.5\rho)M$ samples, so their intersection has dimension at least $k+1$. $\mathcal F\ni\mathbb F_2^n$ is nonempty. Let $D$ be the least dimension in $\mathcal F$ and $V_1$ a member of dimension $D$ chosen by a fixed rule from the samples; on $E_1$, $D\ge k+1$.
- Fail: some $W$ of dimension at most $k$ has $\hat\mu_X(W)>1-0.75\rho$, i.e. $X^{-1}(W)\in\mathcal F$.
- Case $D\le2k$. On Fail, $X^{-1}(W)\cap V_1$ has dimension at least $k+1$ and maps into $W$, so $X$ is not injective on $V_1$. Given the samples this has probability at most $2^{D-d}\le2^{2k-d}\le2^{-8}$.
- Case $D\ge2k+1$. On Fail let $I=\{i:Xs_i\in W\}$ and $J\subseteq I$ maximal with $(Xs_j)_{j\in J}$ independent ($|J|\le k$; then $(s_j)_{j\in J}$ is independent too). $\mathrm{span}\{s_i:i\in I\}\in\mathcal F$ has dimension at least $2k+1\ge|J|+k+1$, so there is $E\subseteq I\setminus J$, $|E|=k+1$, with $s_J\cup s_E$ independent, and $Xs_E\subseteq\mathrm{span}(Xs_J)$. For fixed index sets $(J,E)$ with $s_J\cup s_E$ independent, the images are independent and uniform, so this has probability at most $(2^{|J|}/2^d)^{k+1}\le2^{(k-d)(k+1)}$. There are at most $(eM/k)^k(eM/(k+1))^{k+1}\le2^{(2k+1)\Lambda}$ pairs, so the probability is at most $2^{(2k+1)\Lambda-(2\Lambda+8)(k+1)}\le2^{-16}$.
- On $E_1\cap E_2\cap\overline{\mathrm{Fail}}$: $\mu_X(W^\star)\le\hat\mu_X(W^\star)+\rho/4\le1-\rho/2$. The failure probability is at most $p_1+p_2+2^{-8}+2^{-16}$. With the stated $M$ and $\beta=\rho/2\le1/8$ one has $p_1+p_2<2\cdot10^{-7}$ (Section 7.1), so the total is below $0.005$. $\square$

### 7.1 The numbers $p_1,p_2$

With $\beta=\rho/2\le1/8$ and $M=\lceil64(k+1)\ln(8/\beta)/\beta^2\rceil$ (which equals the $M$ above): $(M-k)\beta^2/8\ge7.9(k+1)\ln(8/\beta)$ and $\sum_{j\le k}\binom Mj\le(eM/k)^k$ with $k\ln(eM/k)\le3.4k\ln(8/\beta)$, so $p_1\le e^{-4.5(k+1)\ln(8/\beta)}<10^{-7}$; and $p_2=e^{-M\beta^2/2}<10^{-7}$. `verify.py` checks these inequalities on a grid of $(k,\rho)$.

## 8. Dimension reduction that preserves distance

**Lemma 8.1 (surjective pullbacks).** Let $\mathcal C$ be closed under affine pullbacks, $L\colon\mathbb F_2^d\to\mathbb F_2^{k'}$ linear and surjective, $c\in\mathbb F_2^{k'}$, and $h\colon\mathbb F_2^{k'}\to\{\pm1\}$. Then $\mathrm{dist}(h(L\cdot+c),\mathcal C(d))=\mathrm{dist}(h,\mathcal C(k'))$.

*Proof.* ($\le$) Pull back the closest $h'\in\mathcal C(k')$; $Lu+c$ is uniform when $u$ is. ($\ge$) Take a linear section $S$ with $LS=\mathrm{id}$ and write $u=Sy+z$ with $z\in\ker L$. For $G\in\mathcal C(d)$, $\mathrm{dist}(h(L\cdot+c),G)=\mathbb E_z\Pr_y[h(y+c)\ne G(Sy+z)]$, and each $y'\mapsto G(Sy'-Sc+z)$ lies in $\mathcal C(k')$. $\square$

**Lemma 8.2 (far from low Fourier dimension survives restriction).** Let $k\ge0$, $0<\varepsilon_A\le1/4$, $\mathrm{dist}(f,\mathcal D_k(n))\ge\varepsilon_A$, $\eta=\varepsilon_A2^{-k/2}/16$, $\tau=\eta^2/32$. If $d\ge\lceil4\log(1/\eta)\rceil+12$, $d\ge8\log(1/\eta)+27$, and $d$ satisfies the hypothesis of Lemma 7.1 with $\rho=\varepsilon_A$, then $\Pr_{X,b}[\mathrm{dist}(f_R,\mathcal D_k(d))\ge3\varepsilon_A/64]>0.989$.

*Proof.* Step 1 (distance and weight). For a subspace $U$ let $P_Uf$ be the average of $f$ over cosets of $U^\perp$ and $g_U=\mathrm{sign}(P_Uf)\in\mathcal D_k(n)$ when $\dim U\le k$. On a coset with a fraction $p$ of $-1$ values, $1-(P_Uf)^2=4p(1-p)\ge2\min(p,1-p)$. Averaging, $1-\mu_f(U)\ge2\,\mathrm{dist}(f,g_U)\ge2\varepsilon_A$, so $m_k(\mu_f)\le1-2\varepsilon_A$. Conversely, if $G$ has Fourier support in $W$, then $4\,\mathrm{dist}(f_R,G)=\|f_R-G\|^2\ge1-\mathrm{wt}_R(W)$ where $\mathrm{wt}_R(W)=\sum_{t\in W}\hat f_R(t)^2$.

Step 2. Write $f=F_H+h$ with $F_H=\sum_{\alpha\in H}\hat f(\alpha)\chi_\alpha$. Consider three events: (i) $\max_t|\hat h_R(t)|\le\eta$ (Lemma 6.3; failure $<0.0018$); (ii) $X$ is injective on $H$ (failure at most $\binom{|H|}2 2^{-d}<2^{19}\eta^{-8}2^{-d}\le2^{-8}$); (iii) the conclusion of Lemma 7.1 for $\mu=\mu_f$, $\rho=\varepsilon_A$ (failure $<0.005$).

Step 3. On the three events, for every $W$ of dimension at most $k$, by the triangle inequality in $\ell_2(W)$,

$$\sqrt{\mathrm{wt}_R(W)}\le\Big(\sum_{t\in W}\widehat{(F_H)_R}(t)^2\Big)^{1/2}+\Big(\sum_{t\in W}\hat h_R(t)^2\Big)^{1/2}.$$

By (ii) each $t$ receives at most one $\alpha\in H$, so the first sum is $\sum_{\alpha\in H,X\alpha\in W}\hat f(\alpha)^2\le\mu_{f,X}(W)\le1-\varepsilon_A/2$ by (iii) (the signs $(-1)^{b\cdot\alpha}$ disappear when squared). The second term is at most $2^{k/2}\eta=\varepsilon_A/16$ by (i). So $\sqrt{\mathrm{wt}_R(W)}\le1-\varepsilon_A/4+\varepsilon_A/16$, hence $\mathrm{wt}_R(W)\le1-3\varepsilon_A/16$ and $\mathrm{dist}(f_R,\mathcal D_k(d))\ge3\varepsilon_A/64$. The total failure probability is less than $0.0018+2^{-8}+0.005<0.011$. $\square$

**Theorem 8.3 (dimension reduction).** Let $\mathcal C$ be closed under affine pullbacks, with $\mathcal C(m)\subseteq\mathcal D_k(m)$ for all $m$. Let $0<\varepsilon\le1/2$, $M=\lceil4096(k+1)\ln(64/\varepsilon)/\varepsilon^2\rceil$ and

$$d'(k,\varepsilon)=\max\Big\{2k+\lceil4\log(1/\varepsilon)\rceil+36,\ \ 4k+8\log(1/\varepsilon)+75,\ \ k+2\log\frac{eM}{\max(k,1)}+8\Big\}=O(k+\log(2/\varepsilon)).$$

For every integer $d\ge d'(k,\varepsilon)$, every $n$ and every $f$ with $\mathrm{dist}(f,\mathcal C(n))\ge\varepsilon$: $\Pr_{X,b}[\mathrm{dist}(f_R,\mathcal C(d))\ge3\varepsilon/256]\ge0.98$. If $f\in\mathcal C(n)$ then $f_R\in\mathcal C(d)$ always.

*Proof.* Completeness is closure under pullbacks.

Case A: $\mathrm{dist}(f,\mathcal D_k(n))\ge\varepsilon/4$. Apply Lemma 8.2 with $\varepsilon_A=\varepsilon/4$; then $\eta=\varepsilon2^{-k/2}/64$ and the three conditions on $d$ are the three terms of $d'$ (for $k=0$ the condition $d\ge\log(1/\varepsilon)+10$ is implied by the first term). Since $\mathcal C(d)\subseteq\mathcal D_k(d)$, $\mathrm{dist}(f_R,\mathcal C(d))\ge3\varepsilon/256$ with probability more than $0.989$.

Case B: some $g\in\mathcal D_k(n)$ has $p:=\mathrm{dist}(f,g)<\varepsilon/4$. Then $\mathrm{dist}(g,\mathcal C(n))\ge3\varepsilon/4$, and $g=h\circ L$ with $L\colon\mathbb F_2^n\to\mathbb F_2^{k'}$ linear surjective, $k'\le k$. Now $g_R=h(LX^T\cdot+Lb)$ and $LX^T$ is a uniform $k'\times d$ matrix, which fails to be surjective with probability at most $2^{k'-d}\le2^{-7}$. When it is surjective, Lemma 8.1 (twice) gives $\mathrm{dist}(g_R,\mathcal C(d))=\mathrm{dist}(h,\mathcal C(k'))=\mathrm{dist}(g,\mathcal C(n))\ge3\varepsilon/4$. The points $X^Tu+b$ ($u\in\mathbb F_2^d$) are pairwise independent and uniform, so $\mathrm{dist}(f_R,g_R)$ has mean $p$ and variance at most $p/2^d$; by Chebyshev, $\Pr[\mathrm{dist}(f_R,g_R)\ge p+\varepsilon/8]\le64p/(2^d\varepsilon^2)<16/(2^d\varepsilon)\le2^{-7}$ (as $d\ge\log(1/\varepsilon)+11$). So with probability at least $1-2^{-6}$, $\mathrm{dist}(f_R,\mathcal C(d))\ge3\varepsilon/4-\varepsilon/4-\varepsilon/8=3\varepsilon/8$. $\square$

## 9. Theorem T: upper bound

**Theorem T.** Let $s\ge0$, $0<\varepsilon\le1/2$, $n\ge1$, $d=\lceil d'(2s+1,\varepsilon)\rceil$ and $t=\lceil(256/(3\varepsilon))(\ln|\mathcal M_s(d)|+\ln10)\rceil$. The tester chooses uniform $X\in\mathbb F_2^{d\times n}$, $b\in\mathbb F_2^n$ and $u_1,\dots,u_t\in\mathbb F_2^d$, queries $f(X^Tu_i+b)$, and accepts if and only if some $G\in\mathcal M_s(d)$ satisfies $G(u_i)=f(X^Tu_i+b)$ for all $i$. It is non-adaptive, accepts every $f\in\mathcal M_s(n)$ with probability $1$, rejects every $f$ that is $\varepsilon$-far from $\mathcal M_s(n)$ with probability at least $0.88$, and makes

$$t=O\big(((s+1)^2+(s+1)\log(2/\varepsilon))/\varepsilon\big)$$

queries.

*Proof.* Completeness: $f_R\in\mathcal M_s(d)$ by Lemma 6.1(b). Soundness: by Lemma 6.1(a) and Theorem 8.3 with $k=2s+1$, with probability at least $0.98$, $f_R$ is $3\varepsilon/256$-far from $\mathcal M_s(d)$; then each $G$ survives with probability at most $(1-3\varepsilon/256)^t\le1/(10|\mathcal M_s(d)|)$, and a union bound gives $0.1$. The total false-acceptance probability is at most $0.12$. By Lemma 6.1(c), $\ln|\mathcal M_s(d)|\le(s^2+(2d+2)s+d+1)\ln2$ with $d=O(s+\log(2/\varepsilon))$. $\square$

The same proof gives, for any class $\mathcal C$ as in Theorem 8.3 with every $\mathcal C(m)$ nonempty, a one-sided non-adaptive tester with $O((\log|\mathcal C(\lceil d'(k,\varepsilon)\rceil)|+1)/\varepsilon)$ queries.

## 10. Lower bounds for $\mathcal M_S$

### 10.1 The hard family

Let $S\ge6$ and $2^{-2S/3-2}\le\varepsilon\le1/4$. Put $t=\lfloor\log(1/(4\varepsilon))\rfloor$, so $0\le t\le2S/3$, $2^{-t-2}\ge\varepsilon$ and $2^t>1/(8\varepsilon)$. Put $r=4(S-t)$, so $r\ge4S/3\ge8$, $t\le r/2$ and $S=r/4+t$. Let $n\ge n_0:=2r+t\ (\le8S)$. For $M\in\mathbb F_2^{r\times r}$ put $q_M(x,y)=x^TMy$ and

$$f_M(x,y,w,z)=q_M(x,y)\cdot w_1\cdots w_t\qquad(x,y\in\mathbb F_2^r,\ w\in\mathbb F_2^t,\ z\in\mathbb F_2^{n-n_0}),$$

with values in $\{0,1\}$. Let $T$ be a uniform affine bijection of $\mathbb F_2^n$ and $F_M=f_M\circ T$. Note $F_{A+B}=F_A\oplus F_B$.

**Lemma 10.1.** (a) If $\mathrm{rk}\,M\le r/4$ then $F_M\in\mathcal M_S(n)$. (b) If $M$ is invertible then $F_M$ is $\varepsilon$-far from $\mathcal M_S(n)$.

*Proof.* (a) $q_M$ is a sum of $\mathrm{rk}\,M$ products of linear forms ($\mathrm{rk}\,M$ ANDs), and the product with $w_1\cdots w_t$ costs $t$ more ANDs. So $\mathrm{MC}(f_M)\le r/4+t=S$, and composition with $T$ does not change it.

(b) Distances are invariant under $T$ because the class is closed under affine bijections. For $h\in\mathcal M_S(n)$, counting only inputs with $w=1\cdots1$, $\mathrm{dist}(f_M,h)\ge2^{-t}\,\mathbb E_z\,\mathrm{dist}(q_M,h_z)$ where $h_z=h(\cdot,\cdot,1\cdots1,z)\in\mathcal M_S(2r)\subseteq\mathcal D_{2S+1}(2r)$. For invertible $M$, every Fourier coefficient of $(-1)^{q_M}$ has absolute value $2^{-r}$. For $G\in\mathcal D_k$ the sum of $|\hat G|$ is at most $2^{k/2}$. So the correlation is at most $2^{S+1/2-r}=2^{t-3r/4+1/2}\le2^{-r/4+1/2}\le2^{-3/2}$, and $\mathrm{dist}(q_M,h_z)\ge1/2-2^{-5/2}>1/4$. Hence $\mathrm{dist}(F_M,\mathcal M_S(n))\ge2^{-t-2}\ge\varepsilon$. $\square$

### 10.2 Theorem LB

**Theorem LB.** Assume the Sherstov–Storozhenko theorem (Section 0.4). There is an absolute constant $c>0$ such that for $S\ge6$, $2^{-2S/3-2}\le\varepsilon\le1/4$ and $n\ge8S$, every non-adaptive $\varepsilon$-tester for $\mathcal M_S(n)$ with two-sided error $1/3$ makes at least $cS^2/\varepsilon$ queries, and every adaptive one makes at least $cS^2$ queries.

*Proof.* Use the family of Section 10.1. Alice holds $A$, Bob holds $B$, with the promise $\mathrm{rk}(A+B)\in\{r/4,r\}$. The public randomness is $T$ together with the tester's randomness. For a query $z$, write $Tz=(x,y,w,z')$. If $w\ne1\cdots1$ (a miss), the answer $F_{A+B}(z)$ is $0$, known to both without communication. If $w=1\cdots1$ (a hit), Alice sends $F_A(z)$ and Bob sends $F_B(z)$, and both learn $F_{A+B}(z)=F_A(z)\oplus F_B(z)$. Both simulate the tester and output its decision; by Lemma 10.1 this solves the promise problem with error at most $1/3$.

Non-adaptive testers: the query points do not depend on $T$, and for each fixed $z$ the point $Tz$ is uniform, so the expected number of hits is $\nu=q2^{-t}$. The number of hits is public; abort when it exceeds $12\nu$ (probability at most $1/12$ by Markov). This protocol has error at most $5/12$ and communication at most $24\nu$. A constant number of repetitions with a majority vote brings the error to $1/4$. The Sherstov–Storozhenko theorem with $\mathbb F=\mathbb F_2$, matrices of size $r\times r$, $r/4$ in place of $r$ and $r$ in place of $R$ gives $O(\nu)\ge c'(1+r^2/16)$. So $q=\nu2^t\ge c''r^22^t\ge c''(16S^2/9)/(8\varepsilon)$.

Adaptive testers: the number of hits is at most $q$ with probability $1$, so the protocol communicates at most $2q$ bits without aborting; after amplification, $q=\Omega(r^2)=\Omega(S^2)$. $\square$

**Corollary LB.** In the range of Theorem LB (and assuming the same theorem), the non-adaptive query complexity of $\varepsilon$-testing $\mathcal M_S(n)$, one-sided or two-sided, is $\Theta(S^2/\varepsilon)$.

*Proof.* In this range $\log(2/\varepsilon)\le2S/3+3$, so Theorem T gives $O(S^2/\varepsilon)$ with one-sided error. A two-sided lower bound applies to one-sided testers. $\square$

### 10.3 Theorem LBad

**Theorem LBad.** Let $S\ge24$, $2^{-2S/3-2}\le\varepsilon\le1/4$ and $n\ge8S+20$. Every adaptive $\varepsilon$-tester for $\mathcal M_S(n)$ with two-sided error $1/3$ makes more than $S/(288\varepsilon)$ queries. This does not use any external theorem. Together with Theorem LB (adaptive part), adaptive testers need $\Omega(S^2+S/\varepsilon)$ queries in this range.

*Proof.* Use Section 10.1 with $r=4(S-t)\ge4S/3\ge32$ and $m=\lfloor r/8\rfloor\ge4$. Let YES be $F_M$ for a fixed $M$ of rank $r/4$ and NO be $F_M$ for a fixed invertible $M$; YES is in $\mathcal M_S(n)$ and NO is $\varepsilon$-far (Lemma 10.1). Let $\rho=\mathrm{rk}\,M$ (so $\rho\ge r/4$) and let $B$ be the polar form of $q_M$, of rank $2\rho$.

*Replacement.* Write $F_M(z)=\Phi(z)\cdot1[\Lambda z=c]$ with $\Phi(z)=q_M(\pi z+\sigma)$, where $(\pi,\Lambda)$ are the first $2r+t$ rows of the linear part of $T$ and $(\sigma,c)$ the corresponding shift. These rows are uniform among linearly independent tuples; replacing them by a fully uniform matrix changes the distribution by at most $2^{2r+t-n}\le2^{-20}$ in total variation. From now on $\pi,\sigma,\Lambda,c$ are independent and uniform, and $V=\{z:\Lambda z=c\}$. The IDEAL world replaces $\Phi$ by a uniformly random polynomial of degree at most 2, independent of $(\Lambda,c)$.

Fix the tester's randomness, so it is a deterministic decision tree. Give it extra information: at each new hit (defined below) it also learns the restriction of $\Phi$ to the affine hull of all hits so far. This can only increase its distinguishing power.

*Step 1 (few affinely independent hits).* A new hit is a query in $V$ outside the affine hull of earlier hits. Queries inside that hull are automatically in $V$ and their answers are already known. Fix $\Phi$ arbitrarily. Then the run up to the $(m+1)$-th new hit is determined by the set of times of the new hits, and the $m+1$ corresponding points are fixed and affinely independent; they all lie in $V$ with probability $2^{-t(m+1)}$. Hence $\Pr[\text{at least }m+1\text{ new hits among }q\text{ queries}]\le\binom q{m+1}2^{-t(m+1)}\le(eq/((m+1)2^t))^{m+1}$, which is at most $2^{-(m+1)}$ if $q\le(m+1)2^t/(2e)$. This holds in every world.

*Step 2 (new coefficients are nearly uniform).* Let the hull have base point $p_0$ and independent directions $a_1,\dots,a_j$, and put $x_0=\pi p_0+\sigma$, $v_i=\pi a_i$. On the hull, $\Phi(p_0+\sum c_ia_i)$ is a quadratic polynomial in $(c_i)$ with constant term $q_M(x_0)$, linear coefficients $q_M(v_i)+B(x_0,v_i)$ and quadratic coefficients $B(v_i,v_l)$. A new hit in direction $a_{j+1}$ reveals $(B(v_1,v_{j+1}),\dots,B(v_j,v_{j+1}),\ q_M(v_{j+1})+B(x_0,v_{j+1}))$. Given everything seen so far, $v_{j+1}$ is uniform. If $v_1,\dots,v_j$ are independent modulo the radical of $B$ (failure of this at step $j$ has probability at most $2^{j-2\rho}$), the first $j$ values are uniform, and given them the last one is the value of a quadratic whose polar form has rank at least $2\rho-2j$, on an affine subspace, so its bias is at most $2^{-(\rho-j)}$. The constant term $q_M(x_0)$ has bias at most $2^{-\rho}$. In the IDEAL world the new coefficients are exactly uniform given the past. Whether a query is a hit has the same conditional distribution in every world.

*Step 3 (comparison).* Stop the run at the $(m+1)$-th new hit, before its coefficients are revealed. By the chain rule, the stopped transcripts of a world and of IDEAL differ in total variation by at most $\sum_{j<m}(2^{j-2\rho}+2^{j-\rho-1})+2^{-\rho-1}\le2^{m-\rho}$ (using $\rho\ge2$, $m\ge1$). The stopped transcript shows whether the stop occurred, so for the event "accept", the acceptance probabilities differ by at most $2^{m-\rho}+2^{-(m+1)}+2^{-20}$. With $\rho\ge r/4$, $m\le r/8$, $r\ge32$ and $m\ge4$: $2^{m-\rho}\le2^{-r/8}\le1/16$ and $2^{-(m+1)}\le1/32$. Comparing YES with IDEAL and IDEAL with NO, the acceptance probabilities of YES and NO differ by at most $2(1/16+1/32+2^{-20})<1/3$. Averaging over the tester's randomness (Yao's principle), no tester with $q\le(m+1)2^t/(2e)$ queries has error $1/3$ on both. Hence $q>(m+1)2^t/(2e)>(r/8)\cdot2^t/6\ge(4S/3)/(48\cdot8\varepsilon)=S/(288\varepsilon)$. $\square$

## 11. Relation to known results

- **Testing circuit size in the literature.** The testing-by-implicit-learning line [DLM+07, CGM11, Bsh20] treats size-$s$ circuits with AND/OR/NOT gates of unbounded fan-in. There the best bounds we found are $\tilde O(s^2/\varepsilon)$ queries [Bsh20] and $s^{\Omega(1)}$ [ABCGM13] for constant $\varepsilon$. This note does not address that model, and the polynomial gap there is untouched.
- **Part I for large $n$ follows from known results.** In the fan-in-2 full-basis model, $\mathcal C_s$ is a permutation-closed subclass of $(s+1)$-juntas with $O(s\log s)$ description length. For $n$ larger than about $s^2$, the lower bound $\Omega(s\log s)$ follows from Sağlam's $k$-Hamming-distance theorem [Sag18, Theorem 1.8] with the reduction of Blais–Brody–Matulef [BBM12, Lemma 2.4] applied to parities on $s+1$ versus $s+3$ variables, and a two-sided upper bound $O(s\log s/\varepsilon^2)$ follows from [CGM11, Corollary 1]. So for large $n$, Corollary 1 is essentially a corollary of known theorems. We found no source that states it for this model.
- **What is not covered by those results (Part I).** Their lower-bound argument gives only $O(n)$ when $n\le s$, and nothing when $s\ge n-1$. Theorem B covers all $n$ with $2^n\ge Ks\log(s+2)$, including $s\ge n$. The general lower bound for small circuits [ABCGM13] gives $s^{\Omega(1)}$. The generic route [Gol17, Proposition 1.11; Gar12, Lemma 6.4.2] distinguishes a class from uniformly random functions using families that are exactly $k$-wise independent; Theorem A uses instead pointwise domination of the uniform distribution by a single distribution on small circuits. Its size bound $n+q/\log q$ matches the Shannon function for partial functions of Andreev, Clementi and Rolim [ACR97], whose statement is of the form "for every partial function there is a circuit", whereas Theorem A is of the form "one distribution works for all point sets and labellings". In our literature search we did not find the distributional form of Theorem A, the lower bound of Theorem B for small $n$, or the one-sided $O(s\log(s+2)/\varepsilon)$ form of Theorem C.
- **Part II.** The upper bound uses the standard pattern "compress by a random linear map, then compare against all candidates". A compression lemma with additive error and dimension $O(k\log(1/\beta))$ appears in Chen [Che26, Theorem 6.1]; Lemma 7.1 is a multiplicative form with dimension $O(k+\log(1/\rho))$, proved here directly. Reductions from communication complexity to testing quadratic or bilinear classes with constant $\varepsilon$ are known [BBM12, GWX13, BCK14]; Theorem LB combines such a reduction with padding on a hidden affine subspace of codimension $t$ to gain the factor $1/\varepsilon$. In our literature search we did not find a polynomial upper bound for testing multiplicative complexity at most $s$, nor a non-adaptive bound of the form $\Theta(S^2/\varepsilon)$ for this class.
- **Searches.** We searched arXiv, ECCC, publisher pages, the citation lists of [CGM11], and general web search (December 2026) for testing circuit size, testing multiplicative complexity, and testing small circuits. This does not establish priority, and the results may be known to experts.

## 12. Scope and limits

- **Not circuit lower bounds.** Nothing here is a lower bound on the circuit size or multiplicative complexity of an explicit function. Corollary 2 is a limitation only for procedures that look at point values.
- **Dependence on $\varepsilon$.** In Part I the upper bound is $O(s\log(s+2)/\varepsilon)$ while the lower bound does not depend on $\varepsilon$; Corollary 1 is for constant $\varepsilon$ only. In Part II the adaptive bounds $\Omega(S^2+S/\varepsilon)$ and $O(S^2/\varepsilon)$ do not match.
- **Ranges.** Part I says nothing when $2^n<Ks\log(s+2)$ (near saturation of the class), and Theorem C needs $s\ge1$. Part II's lower bounds need $n\ge8S$ (or $8S+20$) and $\varepsilon\ge2^{-2S/3-2}$.
- **Non-adaptive testing in Part I.** For $n$ much larger than any polynomial in $s$, no non-adaptive upper bound is claimed.
- **Other models.** Part I uses the full binary basis with every gate charged; it is not claimed for bases that charge negations separately, for monotone circuits, for formulas, or for unbounded fan-in. Theorem C's completeness argument uses that negations of inputs can be absorbed into gates.
- **Constants.** $A_\delta$, $s_0$, $K$, $c_1$, $c$ are not optimized; the proofs give $A_{1/12}$ of order $10^3$ and $c_1$ of order $10^{-4}$.
- **External theorems.** Theorem C and Corollary 1 assume Blais's theorem; Theorem LB and Corollary LB assume the Sherstov–Storozhenko theorem. Their proofs were not checked here.
- **Running time.** The upper bounds enumerate all small circuits; they are not efficient testers.
