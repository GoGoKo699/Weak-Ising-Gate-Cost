# A mixed catalyst for an entire layer of weak gates

Let Alice and Bob implement the product of the n remote ZZ rotations of angle $`1/n`$` by LOCC. Include the two designated catalyst shares in the output channel and compare against the ideal gate **tensored with the original mixed catalyst**, at half-diamond error `$`\epsilon`$. All other workspace starts locally, with no correlated side information about the catalyst. Returning a purification is outside this model.

The minimum $`\log_2 D`$` for local catalyst dimension D is `$`\Theta(1/\epsilon)`$`, uniformly even in positive n. Lending the worst-case stock of Bell pairs from a uniform stack would instead pay for order `$`\log(1/\epsilon)`$ pairs per step for long rows. Here the amount consumed changes with the random history. The cost bound comes from compressing all the resource states for many steps together.

## Shorten the list

For an integer m take L a power of two in $`[m,2m)`$`. Independently draw L uniform positions with replacement and execute the rotation of angle `$`1/L`$` at each. Write `$`A_j(X)=i[Z_{A_j}Z_{B_j},X]`$`, with the subscript on the operator denoting its two sites. The diamond norms of these generators are at most two. With `$`\bar A`$ their mean, comparing the series after the linear term gives

```math
\left\|\mathbb E_j e^{A_j/L}-e^{\bar A/L}\right\|_\diamond
\le 4 e^2/L^2.
```

Telescoping L trace-preserving steps costs at most $`2e^2/L`$ in half-diamond distance to the target. This is a classical random list of **rotations**, with no measurement of the data. Its length controls the number of resource pools even for arbitrarily large n.

## Prepare supplies for m uses

Write $`a=\log_2 L`$`. At stage `$`j\lt a`$ use one fresh pair

```math
\cos(\theta_j)|00\rangle+i\sin(\theta_j)|11\rangle,
\qquad \theta_j=2^j/L .
```

Each lab applies a local Z controlled by its half and measures that half in the X basis. Each sign pair yields one half times the desired rotation or its inverse, according to sign parity. The four probabilities are exactly a quarter on every input, including an input with a reference. A negative parity leaves twice the angle to correct. At stage a use one Bell pair to implement the last correction deterministically by remote selection. This is the angle-doubling mechanism of [Cirac et al.](https://arxiv.org/pdf/quant-ph/0007057), with a finite fallback.

Stock $`2mL/2^j`$` pairs at each stage through a, and keep a local counter of the number consumed in each pool. In the ideal process with unlimited supplies the number reaching a stage has law `$`\mathrm{Bin}(mL,2^{-j})`$ over the m uses. Thus the probability of exhausting any pool and needing another pair is bounded by

```math
\delta=(a+1)e^{-m/3}
```

by a binomial upper tail bound. On shortage set a local failure flag on each side, stop using the stock and use the identity for any remaining steps. All branches are counted. The counters and flag occupy $`O(\log^2 m)`$ bits locally. Shared outcomes can be tracked by ordinary classical messages.

## Compress before borrowing

Consider the full product stock, with squared Schmidt coefficients $`p_w`$` in the aligned binary word basis. For `$`\alpha=3/4`$`, factorization and `$`\ln(1+x)\le x`$ give

```math
\ln \sum_w p_w^\alpha
\le 2m\sum_{j=0}^{a-1}(2^j/L)^{2\alpha-1}
 +2m(1-\alpha)\ln 2
\le C m .
```

Keep only words of probability at least $`e^{-K m}`$`. Their number is at most `$`e^{K m}`$`, and the discarded mass is at most `$`\exp[(C-(1-\alpha)K)m]`$`. For sufficiently large fixed K the normalized truncated stock has trace distance `$`\eta\le e^{-m}`$ from the full stock.

This rank bound must still hold on the **returned** registers. At fixed counters every surviving word is a suffix in each pool, with product probability at least its original word probability. Hence there are at most $`e^{K m}`$` admissible residual words per counter tuple. Encode them by local isometries controlled by the counters. During a use, the labs may decode locally, act, and encode again. No operation mixes the unconsumed bits into other basis labels. This remains true for the truncated stock, whose spent and remaining portions may be entangled. The isometries need only agree on the reachable subspaces and extend to local channels by a default output elsewhere. The joint local dimension therefore has logarithm `$`O(m)`$.

## Compare the whole return

In decoded coordinates let $`\sigma_i`$` be the residual state after i dummy uses on fixed product data, starting with the truncated stock, with all dummy outputs discarded. Supply the mixture `$`\sigma=m^{-1}\sum_{i=0}^{m-1}\sigma_i`$ in its compressed form. The parties receive no external label i.

For the full stock, on every history without shortage the unused pairs factor from the data. The rotation lists are independent of the sign coins controlling the counters. Thus one real use after i dummy uses differs from the sampled data channel tensored with the full-stock residual after $`i+1`$` dummy uses by at most `$`\delta`$` in half-diamond distance. The two outputs agree on all good histories, and bad histories have the same probabilities. Replacing the full stock by the truncated one on each side costs at most `$`2\eta`$ by contraction, including arbitrary data references. This comparison can be made in the larger decoded space because all truncated outputs lie in the relevant code.

Averaging over i shifts the mixture by one step. Only the two end states remain in the difference, costing at most $`1/m`$. The total error is bounded by

```math
2e^2/L+\delta+2\eta+1/m.
```

Taking $`m=\lceil 32/\epsilon\rceil`$ suffices for small error. This is an existence and dimension bound with unrestricted local computation.

## Repeat to lower-bound dimension

On each side prepare the local cat state on all n qubits. The entire row implements one logical ZZ gate with coefficient one. Its output has largest squared Schmidt coefficient $`q=\max(\cos^2 1,\sin^2 1)\lt1`$`. Repeat the protocol h times on fresh inputs, feeding back only the designated catalyst shares. The distance from the h ideal outputs tensored with the catalyst is at most `$`h\epsilon`$ by induction. Apply contractivity to the actual and ideal previous states first, then use the one-step guarantee only on the ideal catalyst.

After discarding the catalyst the actual outputs have Schmidt number at most D by LOCC, even for an initial mixture. The projector onto the h pure targets therefore passes with probability at most $`D q^h`$` by the Schmidt support bound. Consequently `$`D q^h\ge 1-h\epsilon`$`. Take `$`h=\lfloor 1/(2\epsilon)\rfloor`$.

The gate problem supplies the logical encoding and remote selection. [Catalytic Dense Coding](https://github.com/GoGoKo699/Catalytic-Dense-Coding) supplies the mixture shift and the principle of repeating a joint return test. Here the channel can have error, the only communication is classical and the catalyst can be correlated with the actual output within the error budget.

[Companion analysis in Catalytic-Dense-Coding](https://github.com/GoGoKo699/Catalytic-Dense-Coding/blob/main/science/mixed-catalyst.md). Compare successive residual stocks as channels on entangled inputs. Use repetition to test how much entanglement can be generated before the return error accumulates.

[Reproduce the finite checks](../verification/check_mixed_catalyst.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
