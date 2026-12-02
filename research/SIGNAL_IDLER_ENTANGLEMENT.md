# Distilling the signal and idler with the pump inaccessible

A bright coherent pump can retain information about the generated pair number.
The reduced signal and idler can then be far from every pure state even when
the measured pair counts match the pure-state prediction. The surviving
coherence can be used to produce a maximally entangled
register whose dimension is of order the square root of the initial pump
occupancy.

## Model and statement

Keep the [closed three-mode evolution](THEOREM.md) with a coherent pump of
real amplitude $`\alpha\gt0`$, mean occupancy $`N=\alpha^2`$, and vacuum
signal and idler. At nominal gain $`r`$, use the crossover parameter
$`\lambda=(e^{2r}-1)/(8\alpha)`$. The receivers hold one output mode each.
The pump is inaccessible. They may perform local quantum operations and
classically communicate, with no other shared entanglement. The task is to
produce a pair of $`D`$-level registers with singlet fraction at least
$`1-\varepsilon`$, meaning the overlap with a predetermined maximally
entangled vector of rank $`D`$. Local operations may preserve and manipulate
coherence between number levels. An independent local photon-number twirl
would remove the input coherences used here.

Write $`\eta_\alpha`$ for the explicit state error in the
[number-marking estimate](THEOREM.md). We take $`\alpha\to\infty`$ with
$`\lambda\to\infty`$ and $`\eta_\alpha\to0`$. The latter is guaranteed
by the [sufficient validity window](VALIDITY_WINDOW.md). At any fixed
$`0\lt\varepsilon\lt1`$, the largest rank attainable deterministically
from one output pair satisfies

```math
D_{\max}=\Theta_\varepsilon(\alpha),\qquad
\log_2 D_{\max}=\tfrac12\log_2N+O_\varepsilon(1).
```

The lower bound keeps every number bin. The upper bound holds for any
deterministic LOCC protocol and gives a success-weighted bound for
heralded protocols. For iid copies, under the additional condition
$`\eta_\alpha\log\alpha\to0`$, the one-way and two-way distillation
rates both equal $`\tfrac12\log_2N+O(1)`$ ebits per prepared output pair.
For example, $`\lambda=N^{1/8}`$ satisfies these assumptions. At that
sequence the entropy of the nominal pure squeezed pair is
$`\tfrac58\log_2N+O(1)`$.

## One-copy extraction using all number bins

The exact Hamiltonian conserves $`n_a-n_b`$, so both the exact output
$`\rho_{ab}`$ and its number-marked comparison state are supported on
$`\mathrm{span}\{|k,k\rangle:k\ge0\}`$. Put
$`q=\tanh^2 r`$ and $`p_k=(1-q)q^k`$. The comparison state is

```math
\sigma_{ab}=\sum_{k,l\ge0}\sqrt{p_kp_l}\,
  e^{-(k-l)^2/(8\alpha^2)}|k,k\rangle\langle l,l|,
\qquad
\tfrac12\|\rho_{ab}-\sigma_{ab}\|_1\le\eta_\alpha .
```

For a positive integer $`D`$, each receiver projects onto the subspaces
of number levels $`jD,\ldots,jD+D-1`$ without resolving numbers within a
subspace. The two bin labels $`j`$ always agree. Each receiver uses its own
label to map $`|jD+l\rangle\mapsto|l\rangle`$ and then discards the
label. No pair is rejected, and the labels need not be transmitted. The
map can be implemented on the promised bin subspace by transferring the
fixed offset to a local auxiliary mode; this does not record the residual
number $`l`$.

For $`\sigma_{ab}`$ the remapped state is the same in every bin because the
geometric number distribution has the same conditional shape there. Its
singlet fraction is

```math
F_D(\sigma_{ab})=
\frac{\displaystyle\sum_{l,m=0}^{D-1}
  q^{(l+m)/2}e^{-(l-m)^2/(8\alpha^2)}}
 {\displaystyle D\sum_{l=0}^{D-1}q^l}.
```

For the exact state the fraction differs from this by at most
$`\eta_\alpha`$, by channel contractivity and the variational
characterization of trace distance. For $`D/\alpha\to c\gt0`$, the mean
comparison number $`\mu=q/(1-q)=\sinh^2r\sim2\alpha\lambda`$ implies
$`D(1-q)\to0`$. Thus the geometric weights tend uniformly to one over a
bin, and the Riemann sum gives

```math
F_D(\rho_{ab})\longrightarrow f(c)
= 2\int_0^1(1-u)e^{-c^2u^2/8}\,du .
```

By continuity $`f(c)`$ tends to one as $`c`$ decreases to zero. Taking $`c>0`$
small enough and $`D=\lfloor c\alpha\rfloor`$ gives the lower bound.
The curve determines the bin width for a target fidelity.

## Converse for arbitrary local operations and classical communication

Let $`\Delta\sigma_{ab}=\sum_k p_k|k,k\rangle\langle k,k|`$, a separable
state. On the shared-number subspace, write
$`\sigma_{ab}=P^{1/2} A P^{1/2}`$ with $`P=\mathrm{diag}(p_k)`$ and
$`A_{kl}=e^{-(k-l)^2/(8\alpha^2)}`$. Bounding the operator norm of this
symmetric matrix by its largest absolute row sum gives

```math
\sigma_{ab}\le M_\alpha\Delta\sigma_{ab},\qquad
M_\alpha=\sum_{d\in\mathbb Z}e^{-d^2/(8\alpha^2)}
       =(\sqrt{8\pi}+o(1))\alpha .
```

The row bound applies first to finite restrictions and then to the
infinite operator by density. LOCC maps preserve positivity and send
separable inputs to separable outputs. The latter have overlap with a
rank-$`D`$ maximally entangled vector at most $`1/D`$. For a
trace-nonincreasing LOCC success map the same argument bounds its
unnormalized singlet overlap. The adjoint takes the singlet projector to
an effect, so the approximation error adds at most $`\eta_\alpha`$.
Consequently

```math
p_{\rm succ} F_{\rm succ}
\le M_\alpha/D+\eta_\alpha .
```

Here the probability and fidelity are for the exact output. With unit
success probability this proves the upper bound on $`D`$. The bound applies
to the full attempt rate even when a protocol has a success flag.

## Entanglement distilled from many copies

Let $`p^{\rm ex}_k=\langle k,k|\rho_{ab}|k,k\rangle`$, and let
$`\rho_c`$ be the exact reduced pump. Write $`H_2`$ for Shannon entropy
and $`S`$ for von Neumann entropy, both in bits. The exact
maximally correlated structure gives

```math
E_{\rm dist}^{\rightarrow}(\rho_{ab})
=E_{\rm dist}(\rho_{ab})
=H_2(p^{\rm ex})-S(\rho_c).
```

For the upper bound, use the separable test state obtained by dephasing
$`\rho_{ab}`$ in the pairs $`|k,k\rangle`$. The relative entropy to that
state is $`H_2(p^{\rm ex})-S(\rho_c)`$ because the full
three-mode state is pure. Relative entropy is additive on this product
test state and decreases under LOCC and under measurement of the target
singlet projector. For $`n`$ copies and a rank-$`D`$ output with singlet
fraction $`F`$, the resulting binary relative entropy is at least
$`F\log_2D-h_2(F)`$, where $`h_2`$ is binary entropy. This yields the upper
bound on the asymptotic rate. For achievability, project the signal locally
onto number levels zero through $`K`$. On success the idler is in the same
finite range. Apply the [one-way hashing inequality](https://arxiv.org/abs/quant-ph/0306078)
to the successfully projected pairs, counting all attempts. As $`K`$
increases the projection probability tends to one, and the unprojected
coherent information is obtained by continuity at bounded mean energy.
The two-mode reduced state and the one-mode marginal have finite energy.
The projected states obey the same bound divided by the projection
probability and converge in trace distance. This justifies taking the
cutoff away without a finite-dimensional assumption on the input.

For the rate estimate, the conserved operator $`2n_c+n_a+n_b`$ bounds the
exact mean pump and pair number by $`N`$. The comparison state has mean pair
number $`\mu\sim2\alpha\lambda`$ and pump mean
$`\mathbb E(\alpha-K/(2\alpha))^2`$ with $`K`$ geometric of mean $`\mu`$.
Both are $`O(N)`$ since the explicit estimate $`\eta_\alpha`$ can tend to
zero only if $`\lambda^2/\alpha\to0`$. Winter's
[oscillator entropy continuity bound](https://arxiv.org/abs/1507.07775)
transfers both the entropies from the comparison state with error
$`O(\eta_\alpha\log(N/\eta_\alpha)+h_2(\eta_\alpha))=o(1)`$
under the additional condition above. In particular,
$`H_2(p^{\rm ex})=\log_2\mu+O(1)`$.

It remains to bound the comparison pump entropy. Its purity is

```math
\mathrm{Tr}\,\sigma_c^2
  =\frac{1}{1+2\mu}\sum_{d\in\mathbb Z}q^{|d|}e^{-d^2/(4\alpha^2)}
  =\Theta(\lambda^{-1}).
```

The equality uses the distribution of the difference of two independent
geometric counts. The sum is $`O(\alpha)`$ by Gaussian summation and is
$`\Omega(\alpha)`$ by retaining $`|d|\le\lfloor\alpha\rfloor`$, where
$`q^{|d|}\to1`$ uniformly. The order-two Rényi entropy is therefore
$`\log_2\lambda+O(1)`$ and lower-bounds the von Neumann entropy.

For the upper bound, center the pump quadratures by displacement. The
comparison pump is a mixture of coherent states displaced along one
quadrature, with covariance entries

```math
V_x=\tfrac12+\frac{\mu(1+\mu)}{2\alpha^2},\qquad V_p=\tfrac12 .
```

A further single-mode squeeze equalizes the two variances to
$`\sqrt{V_xV_p}`$ and leaves the entropy invariant.
The transformed mean number is $`\sqrt{V_xV_p}-1/2=O(\lambda)`$.
The maximum entropy at that mean is the entropy of the thermal oscillator,
at most $`\log_2\lambda+O(1)`$. Thus
$`S(\rho_c)=\log_2\lambda+O(1)`$ and
$`H_2(p^{\rm ex})-S(\rho_c)=\log_2\alpha+O(1)`$.

The operational rate uses the coherence retained between signal and idler
after discarding the pump. The width of that coherence is of order
$`\alpha`$, even though the count distribution spreads over order
$`\alpha\lambda`$ levels. The [source comparison](SOURCES.md) places the
distillation result alongside earlier phase-mixture and pump-entanglement
calculations. The [verifier](../scripts/check_signal_idler.py) checks
finite examples from the exact number sectors.
