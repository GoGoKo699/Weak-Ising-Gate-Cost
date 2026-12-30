# Simulating many weak remote Ising gates with a fixed Bell supply

A single weak interaction can still require a whole Bell pair for exact simulation. The difference between exact and approximate cost becomes extensive when many such gates act on disjoint pairs. The right unit of approximation here is the **entire channel**, including its action on entangled inputs.

## Model and results

Alice and Bob hold $`n`$ qubits each. Their target is

```math
U_n=\prod_{j=1}^n e^{i Z_{A_j}Z_{B_j}/n}.
```

The exponent coefficient is $`1/n`$ in radians. The input may be entangled across the laboratories and with a reference. Local quantum operations, private ancillas, classical randomness and two-way classical communication are free. The only shared resource supplied is a stock of Bell pairs. At most $`k`$ pairs may be drawn on **any** branch. There is no postselection. The realized channel averages over all internal randomness and outcomes, including unsuccessful ancillary tests.

Let $`E_n(\epsilon)`$ be the fewest pairs giving half the diamond norm distance to the target channel at most $`\epsilon`$. Then

```math
E_n(0)=n,\qquad
E_n(\epsilon)=\Theta(\log(1/\epsilon))
\quad \text{uniformly for }n\ge1/\epsilon,\quad\epsilon\downarrow0.
```

The construction uses a short random list of product unitaries, then selects among that list **coherently**. The lower bound groups qubits into local repetition codes so that individually weak Schmidt coefficients still carry significant total weight. We also give the [transition to smaller registers](#the-transition-to-smaller-registers).

## Two basic operations

**Remote selection.** Suppose a register in Alice's lab has $`q`$ qubits. A unitary on Bob's data selected by its computational label costs at most $`q`$ Bell pairs. For each bit Alice uses it to control a bit flip on her Bell half, measures that half in the computational basis and sends the result. Bob flips his half on outcome one. On basis labels the net operation coherently appends a copy of the label at Bob, with a uniform measurement record independent of that label. Bob applies the selected unitary and measures his copy in the Hadamard basis. The outcome string gives a known product of phase flips on Alice's register, which she removes. These steps preserve all superpositions, including references. Alice can apply her own selected factors and phases locally. This is the standard remote controlled-operation construction, as in [Eisert et al.](https://arxiv.org/abs/quant-ph/0005101).

One controlled operation per pair implements the target exactly, since in Alice's computational basis each factor selects $`e^{iZ/n}`$ or $`e^{-iZ/n}`$ on Bob's qubit.

**A rank test.** On a product input across the cut, an LOCC protocol with $`k`$ Bell pairs produces a state of Schmidt number at most $`2^k`$. Supply the entire stock at the start. Resolve all local operations and discarded systems into branches with product Kraus operators. Each pure branch has Schmidt rank at most that of the initial pure state. Mixing gives the claim. The bound persists in limits by continuity of overlap with any fixed target.

If a pure target has decreasing squared Schmidt coefficients $`p_i`$, a state of Schmidt number $`R`$ passes its rank-one projector with probability at most $`\sum_{i\le R}p_i`$. For a pure candidate project the target onto the candidate's local support on one side and use Cauchy–Schwarz. The resulting weight is at most the sum of the largest $`R`$ eigenvalues of the reduced state. Then average over candidates. Hence a discarded weight above $`\epsilon`$ violates the required trace distance even on this single input.

On the all-plus product input, each gate creates the state

```math
\cos(1/n)|++\rangle+i\sin(1/n)|--\rangle .
```

All $`2^n`$ joint Schmidt coefficients are nonzero, proving the exact lower bound.

## Encoding one half of the rotation

Write $`V=U_n^{1/2}`$ for the product with coefficient $`1/(2n)`$ and let $`Z_S`$ denote a product of Pauli Z operators over the subset $`S`$. For $`c=\cos(1/(2n))`$ and $`s=\sin(1/(2n))`$,

```math
V=\sum_{S\subseteq[n]}c^{n-|S|}s^{|S|}\,i^{|S|}
 Z_S\otimes Z_S,\qquad (c+s)^n\le e^{1/2}\lt2.
```

Choose a random phased product unitary $`P`$ with each listed term's probability equal to **half** its positive coefficient. Spend the unused probability equally on $`I`$ and $`-I`$. The mean is $`V/2`$. To sample without enumerating the subsets, first enter the subset branch with probability $`(c+s)^n/2`$, then select each position independently with probability $`s/(c+s)`$.

Draw a shared list of $`m`$ independent terms by classical communication. Take $`m`$ a power of two and prepare a uniform index locally. Select the corresponding product operator coherently using the remote operation above and undo the index preparation. The resulting unitary $`W`$ has all-zero index block

```math
A=\frac1m\sum_{j=1}^m P_j.
```

This is an explicit circuit description. One can loop over the list, check equality with the local index using reversible gates, apply the indicated controlled Pauli strings and uncompute the check. The two laboratories can store the list in $`O(nm)`$ classical bits and use $`O(m(n+\log m))`$ local elementary operations per selection by this direct method, with $`O(\log m)`$ auxiliary qubits besides data and stock. No coherent memory oracle or fast local lookup is assumed.

## Amplifying without conditioning on an outcome

Let $`\Pi`$ project onto zero index and $`R=2\Pi-I`$. The unitary $`-WRW^\dagger RW`$ has success block

```math
K=3A-4AA^\dagger A.
```

Expanding the two reflections and using $`W^\dagger W=I`$ gives this identity. This is one step of [oblivious amplitude amplification](https://arxiv.org/abs/1412.4687). If $`A=V/2`$ then $`K=V`$ exactly. For a sampled list discard the index without testing for success. The block $`K`$ is just one Kraus operator of a trace-preserving channel.

Every term with three distinct list positions in the expansion of $`AA^\dagger A`$ factors in expectation to $`(V/2)(V/2)^\dagger(V/2)`$. A random ordered triple of positions has a repeated index with probability at most $`3/m`$. Each term and its ideal comparison have operator norm at most one. Thus, with $`B=\mathbb E K`$,

```math
\|B-V\|\le 24/m .
```

A mean amplitude by itself does not specify a channel. Here **the mean amplitude is a Kraus operator** of the averaged channel. Indeed replace every success amplitude by $`K-B`$. The cross terms cancel upon averaging, giving the decomposition

```math
\mathcal E(\rho)= B\rho B^\dagger+
\mathbb E[(K-B)\rho(K-B)^\dagger]+\mathcal F(\rho),
```

where $`\mathcal F`$ is the average of the other index branches. The last two terms together are completely positive and their trace on any input state, with any reference, is at most $`\|I-B^\dagger B\|\le2\|B-V\|`$. The first term differs from the desired output by trace norm at most $`2\|B-V\|`$ since $`B`$ is a contraction. This proves a half-diamond error at most $`48/m`$. It includes failures and classical randomness and does not require that every list give a good approximation by itself.

Compose two independently sampled halves. The error is at most $`96/m`$ by the triangle inequality and channel contraction. Taking $`m=2^{\lceil\log_2(96/\epsilon)\rceil}`$ for positive small error costs at most

```math
6\lceil\log_2(96/\epsilon)\rceil
```

Bell pairs, one index copy for each of three selections per half, including the inverse selection. Each selection uses two classical messages of $`\log_2 m`$ bits besides agreement on the list. Any finite register size allows local classical probabilities to be rounded. Targeting $`\epsilon/2`$ first and making the total variation error of the two lists at most $`\epsilon/2`$ suffices by convexity. For example, rounding all the $`O(nm)`$ binary sampling probabilities to error $`O(\epsilon/(nm))`$ with a sufficiently small constant works by coupling. The local model allows exact rotations.

## A product input that exposes the cost

An ungrouped all-plus input gives too weak a test when $`n`$ is very large, because its weight away from the dominant term is only order $`1/n`$. Instead let

```math
m=\lfloor 1/(128\epsilon)\rfloor,\qquad
g=\lfloor n/m\rfloor ,
```

for $`n\ge1/\epsilon`$ and sufficiently small $`\epsilon`$ that $`m\ge2`$. Partition the first $`mg`$ pairs into $`m`$ blocks of $`g`$. On each side of each block prepare the local state $`(|0^g\rangle+|1^g\rangle)/\sqrt2`$ and put all unused data in $`|0\rangle`$. The two laboratories share no input entanglement.

Each block acts as one logical ZZ rotation of coefficient $`g/n`$ because all physical Z operators on the local repetition subspace equal logical Z. Thus the squared Schmidt weights are the probabilities of a product of $`m`$ Bernoulli variables with

```math
p=\sin^2(g/n),\qquad \frac1{16m^2}\le p\le\frac1{m^2}.
```

Here $`1/(2m)\le g/n\le1/m`$ and $`\sin t\ge t/2`$ on this interval. The largest weight is the all-zero string, followed by $`m`$ singleton weights $`p(1-p)^{m-1}`$. Each singleton has weight at least $`1/(32m^2)`$ by Bernoulli's inequality. Rank at most $`m/2`$ misses at least half these singletons, a total weight at least $`1/(64m)\gt\epsilon`$. The rank test gives $`E_n(\epsilon)\gt\log_2(m/2)`$. In particular the leading logarithm is unavoidable even with arbitrarily many rounds of interaction.

## The transition to smaller registers

The same methods give a two-parameter estimate. Put $`L=\ln(1/\epsilon)`$ and $`r=\min\{n,\lceil L/\ln L\rceil\}`$. For sufficiently large $`L`$, uniformly in integers $`n\ge1`$,

```math
E_n(\epsilon)=\Theta\big(\min\{L,\ r\ln(en/r)\}\big).
```

Thus the cost saturates at order $`n`$ once the accuracy is sufficiently stringent, and there is an intermediate regime where retaining only the low-weight subsets is useful. The change of logarithm base only affects constants.

**Upper bound.** In the expansion for $`V`$ drop all subsets of size above $`h=\min(n,\lceil4L/\ln L\rceil)`$. If any are dropped their total coefficient mass is at most

```math
\sum_{j\gt h}\frac{(1/2)^j}{j!}\le \frac{2}{(h+1)!}\le e^{-2L}
```

for sufficiently large $`L`$ by $`j!\ge(j/e)^j`$. Give each retained subset of coefficient magnitude $`w`$ a local index amplitude $`\sqrt{w/2}`$. Split the remaining probability equally between opposite identities as before. The zero block now differs from $`V/2`$ by at most $`e^{-2L}/2`$ deterministically. On contractions, $`A\mapsto 3A-4AA^\dagger A`$ is 15-Lipschitz by telescoping its three factors. The same trace-preserving error bound makes the combined error at most $`30e^{-2L}\le\epsilon`$.

The number of index labels is at most $`2+\sum_{j\le h}\binom nj`$. For $`1\le h\le n`$ the sum is bounded by $`(en/h)^h`$ by multiplying the binomial expansion of $`(1+h/n)^n`$ by $`(n/h)^h`$. Thus the address length is $`O(r\ln(en/r))`$ because $`r\le h\le4r`$. The nonuniform state preparation is local and may use a table indexed by all retained subsets. Combining with the sampled construction gives the upper order.

**Lower bound.** The case $`n=1`$ follows from its two nonzero Schmidt weights. For $`n\ge2`$ use the same grouped input with

```math
m=\min(n,\lfloor e^{L/8}\rfloor),\qquad
j=\min\left(m,\left\lfloor\frac{L}{2\ln(16m^2)}\right\rfloor\right).
```

For all large $`L`$ we have $`j\ge1`$. Every string of weight at most $`j`$ has squared Schmidt coefficient at least $`(16m^2)^{-j}(1-p)^m\ge e^{-L/2}/2\gt\epsilon`$. The protocol therefore needs rank at least $`\sum_{i\le j}\binom mi`$. The logarithm of this sum is at least a constant times $`j\ln(em/j)`$. For $`j\le m/2`$ use $`\binom mj\ge(m/j)^j`$, and above that point at least half the strings qualify.

If $`m\ge L^2`$, then $`j\le L`$ and $`j\ge c L/\ln m`$ for a fixed positive constant. Thus $`\ln(m/j)\ge(\ln m)/2`$ gives a lower bound of order $`L`$. Otherwise $`m=n`$ for all sufficiently large $`L`$ and $`j\ge c' r`$, since $`\ln(16m^2)=O(\ln L)`$. Monotonicity of $`z\ln(en/z)`$ on $`(0,n]`$ gives the other claimed bound.

## What is being charged

- Exact operator Schmidt rank is the relevant obstruction for a hard initial stock. [Matsui et al.](https://arxiv.org/abs/2609.39865) treat exact distributed gates and constant auxiliary overhead, including sharp Clifford costs. The sampled construction here uses extra local workspace and approximate simulation.
- [Distributed quantum simulation](https://arxiv.org/abs/2411.02881) provides distributed product-formula, Taylor and signal-processing methods. [Structural resource laws](https://arxiv.org/abs/2612.20863) and [multivariate signal processing](https://arxiv.org/abs/2612.38137) highlight the importance of how controlled terms are accessed. Here the address of a random finite list is the communicated coherent register.
- [Distributed Trotterization](https://arxiv.org/abs/2608.25896) and [gate teleportation for small angles](https://arxiv.org/abs/2608.24345) study strength-dependent entanglement consumption. An expected consumption, an entropy cost, and the worst-case stock of maximally entangled pairs are distinct quantities. The exact rank argument directly fixes the latter in our model.
- A [controlled phase gradient](https://github.com/GoGoKo699/Remote-Gate-Entanglement-Cost) under one simultaneous message exchange and a [collective Ising phase on a tree](https://github.com/GoGoKo699/Quantum-Tree-Phase-Compilation) with Hamming-weight structure pose different resource questions. The target here uses disjoint cross-laboratory pairs with full classical interaction.

The constants in the approximate cost remain open. The [finite check](../verification/check.py) evaluates the success amplitude by direct index evolution, verifies the repeated-index correction and measures the Schmidt weight missed by smaller budgets. It uses only the Python standard library.
