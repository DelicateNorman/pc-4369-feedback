# An inverse-copy separation for operational locality

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Physics Commons PC-4369 / Partial solution / 18 December 2026

## 1. Main result

Gallego et al. [1,2] ask whether every sequential behavior local under **all** allowed finite-copy protocols has a time-ordered local model. The two quantifiers matter: ruling out every fixed copy cutoff does not answer this question. Titov [3,4] already ruled out such cutoffs. We prove a larger, quantitatively robust separation, and solve a class of arbitrary-length feedback protocols exactly.

Use the perfect word family of [3,4]. Fix $k\ge2$. Alice has one setting $(i,b)\in[k]\times\{0,1\}$ and returns a sign $a$. Bob enters $y\in\{-1,+1\}^k$, receives a success bit $H$ with probability $p$ of one, then enters $j\in[k]$ and gets a sign $z$. The behavior $P_p$ is
$$
 \begin{aligned}
 P_p(a,1,z\mid i,b,y,j)&=\frac{p}{4}\left(1+az\,{\bf1}_{i=j} y_j^b\right),\\
 P_p(a,0,z\mid i,b,y,j)&=\frac{1-p}{2}{\bf1}_{z=1}.
 \end{aligned}                                                   \tag{1}
$$
These probabilities have the required prefix constraints and no cross-laboratory signaling. Write $q=2^{-k}$.

**Theorem 1.** For every $N\ge2$, every permitted ordinary Bell test using at most $N$ independent copies of (1) is local if
$$
 \boxed{p\le p_N=\frac{q}{1-2(1-2q)/N}.}                    \tag{2}
$$
This includes preparation with communication and conditioning, arbitrary interleaving and sign-dependent order in the measurement stage. No restriction on feedback is needed for (2). The bound is best possible **within the mixture method of §4**, not known optimal for the tests themselves.

For $k=2$ the time-ordered local threshold is $1/4$, whereas (2) gives $N/[4(N-1)]$. The increment $1/[4(N-1)]$ replaces the sufficient $4^{-N}/(2N)$ in [3]. E.g. $p=3/8$ passes every three-copy test. At $p=p_N$, maximum-over-input total variation distances satisfy
$$
 \operatorname{dist}(P_p,\mathrm{TOLoc})=\frac1{16(N-1)},\qquad
 \operatorname{dist}(P_p,\overline{\mathrm{TOQuant}})\ge\frac1{128(N-1)}
 \quad(k=2).                                               \tag{3}
$$
Here the second set is the closure of time-ordered tensor-product quantum behaviors. In particular a test distinguishing $P_{1/4+\epsilon}$ from ordinary locality needs more than $\lfloor1+1/(4\epsilon)\rfloor$ copies if $0<\epsilon\le1/4$, should such a test exist.

**Theorem 2.** For any finite number of copies, the sharp threshold for locality of all tests with the recursive sign condition of §3 is $1/2$. This includes a common sign order with arbitrary sign feedback, even incompatible word demands at one index on different paths. It also allows different orders in success and failure subtrees. The condition is imposed on Bob's effective queries after preparation; Alice is unrestricted.

**Scope.** We use the word law, preparation reduction and common Alice prior of [3]. Our new steps are a trial with rejection and reuse of the same tables, its two-copy consequence, a positive mixture that converts this to (2), and the quantitative distance estimates. The bounds concern exact Bell locality with no conditioning on final-test outcomes. Neither (2) nor Theorem 2 provides a single non-time-ordered example passing *all* finite tests. The quantum estimate is a consequence for the same family, using the score in [4]; we make no separate submission of the same construction for PC-4370.


## 2. The ordinary Bell test to simulate

In the preparation stage fix a full transcript of positive probability, including local coins as needed. For each path all choices are fixed and the conditioning factors by copy. Untouched boxes remain independent with their old law. If one side is finished only a one-party response remains. If only Bob's first call is made, the word is fixed. On success share fresh independent fair signs $V_i$ and let Alice output $V_i y_i^b$ and Bob $V_j$; on failure take independent fair Alice outputs and $z=1$. These are local continuations. A coarser preparation is a mixture of full records independent of the later Bell settings. Conditioning on the sampled local response tables for such continuations reduces the task to untouched copies [3, § “What must be simulated”].

Fix Bob's input and coins. Complete unused calls by padding after the desired transcript and retain a full record. Write $S$ for the set of successful copies and $z_S$ for their returned signs (all failures return $+1$). Prescribing these determines the transcript, even when the order is adaptive: replay the tree, supplying the prescribed answers by copy identity. At fixed Alice settings the appropriate mass and conditional distribution are:

* draw the flags independently at the per-copy probabilities, then independent fair signs on $S$;
* on each $h\in S$ record the **effective label** $(j_h,\xi_h)=(j_h,y_{h,j_h})$;
* Alice outputs on different copies are conditionally independent, fair except that $i_h=j_h$ on $h\in S$ gives $a_h=z_h\xi_h^{b_h}$.

These rules follow by multiplying (1) along the path. For adaptive Alice the event of her particular transcript asks only about the settings she uses on that path. Thus matching the joint law for every vector of fixed settings and every Bob record suffices. Bob's local simulator may sample a whole transcript in an ordinary Bell model, with no obligation to reproduce its internal causal order at the hidden-variable level.

Use one prior independent of all external settings and strategies. For each $h$ take independent uniform sign vectors $U_h,R_h$ of length $k$, independent between copies, with Alice's table
$$
                 A_h(i,b)=U_{h,i} R_{h,i}^{\,b}.               \tag{4}
$$
The usual time-ordered simulation works at $q$: let $H=1$ precisely when $R_h=y_h$, then respond with $U_{h,j_h}$ on success. Lower probabilities follow by thinning. The bound $p\le q$ for time-ordered locality follows by including Alice's coins and noting that success must permit perfect answers to *all* queries, so $A(j,0)A(j,1)=y_j$ simultaneously. These events are disjoint over words. Section 5 gives a quantitative version.

## 3. Recursive elimination with full sign feedback

A **specification** lists the effective label of each $h\in S$ as a function of $(S,z_S)$, for all prescriptions. An actual tree always gives a label independent of that copy's own sign when other signs and flags are fixed. Labels for failed copies are not used. The following definition uses only this list, not the physical call order.

The empty specification is eliminable. On a nonempty set of copies require a pivot $h$ such that:

1. Whenever $h\in S$, flipping $z_h$ while fixing the other signs and flags leaves **all** effective labels unchanged.
2. Delete copy $h$ in the two lists corresponding to $H_h=1$ and $H_h=0$ respectively, forgetting its own label. Both resulting specifications must be eliminable. The successful list is well defined by part 1.

The choice of pivot in the two smaller lists need not agree. For instance if the labels depend on all flags but only on signs earlier in one common order, remove the last copy first. The order can depend on Bob's external input. One can also first remove a pivot whose flag chooses between opposite orders on the remaining copies. No requirement is made that queries or words be fixed before feedback. For Theorem 2 one needs such a list for each deterministic Bob test after fixing the preparation and local coins (with a padding giving the stated condition).


### Trial, rejection, and freshness

We simulate any eliminable specification at arbitrary individual probabilities $0\le p_h\le1/2$. The induction constructs Bob's output together with the fixed table (4), matching all laws from §2. For the empty list do nothing. Given a pivot $h$:

* First use the successful smaller simulator on the other tables. Its proposed flags and signs determine $h$'s label $(j,\xi)$ in the successful list, without inspecting $h$'s table.
* Accept when $R_{h,j}=\xi$ and an independent coin of parameter $2p_h$ heads. On acceptance keep the proposal, make $h$ successful and set $z_h=U_{h,j}$.
* Otherwise discard the proposal. Make $h$ a failure and run the failure-list simulator on the **same** other tables, with fresh coins.

Given the entire collection of other tables and the proposal coins, acceptance probability is precisely $p_h$. Hence the successful proposal retains its law, including its joint distribution with Alice's other answers. On that branch $z_h$ is fresh fair, the answer for $i=j$ is correct, and for any $i\ne j$ the untouched $U_{h,i}$ makes Alice's answer fair even given the rest of the transcript. On rejection the other tables still have their original product law. Although $R_h$ may now correlate with them, **none of $U_h$ was used**. Therefore at any fixed setting on that copy its mask makes the output unbiased even conditional on all other tables, failure-simulator coins and $R_h$. This proves all joint claims, including the failure branch. Zero-probability branches need not be conditioned on.

Sharpness for the class needs just one copy. Give Bob two words with opposite signs at the same fixed query $j$. In an ordinary local model, condition on a complete deterministic Alice table. Perfect success forces $A(j,0)A(j,1)$ to be the corresponding sign. The two successes must have probabilities summing to at most one. This proves Theorem 2.

### Two exceptions

**Any** deterministic Bob tree on at most two untouched copies has an eliminable specification. With both successful, the identity of the first queried sign is determined before either sign is seen. Remove the other copy. For the singleton successful sets the condition is automatic. Thus the argument also applies to two exceptional copies together with any number of time-ordered local copies: pre-sample response tables for all the latter, then fix them on both sides. The remaining Bob tree uses at most two boxes and the Alice table prior for them does not change with the fixed local resources.


This restriction is real. For three copies collect all flags on the word $(+,+)$, label the copies cyclically, and whenever exactly two succeed query the first of that directed pair at index 1 and the second at index 1 or 2 according to the first sign. Every candidate pivot controls a label for one of these pairs. The list has no pivot, although the mixture below still works.

## 4. A positive tensor identity

We now allow every feedback order. Set $A=1-2q$ and $p=p_N$. Introduce a formal variable $x$ and the linear map on degree-at-most-$N$ polynomials sending $x^j$ to $A^j$ times the normalized symmetrization of $j$ factors $P_0$ and $N-j$ factors $P_q$. Equivalently evaluate a homogeneous form in two commuting symbols by symmetrized tensor products. Since (1) is affine in $p$,
$$
 P_q-A P_0=2q P_{1/2},\qquad
 P_p=(p/q)(P_q-(2A/N)P_0).
$$
Consequently $(p/q)^N(1-2x/N)^N$ maps to $P_p^{\otimes N}$, and $x^j(1-x)^t$ maps to $A^j(2q)^t$ times the symmetrized product with $j$ always-fail copies, $t$ copies at $1/2$ and the rest at $q$. It suffices to expand $(1-2x/N)^N$ nonnegatively in the latter polynomials with $t\le2$, $j+t\le N$.

Write $a_j=\binom Nj(2/N)^j$, zero past $N$. At $N=2$ use $(1-x)^2$ alone. For $N\ge3$, first subtract $(1-x)^2$. The residual starts with $c_2x^2-a_3x^3$, where $c_2=(N-2)/N$. Set
$$
 \beta=\max(0,a_3-c_2),\quad \alpha=a_3-2\beta,\quad
 \gamma=c_2-a_3+\beta .
$$
Next subtract
$$
 x^2\left[\beta(1-x)^2+\alpha(1-x)+\gamma\right].
$$
These coefficients are nonnegative since $a_3/c_2=4(N-1)/(3N)<2$, and $\beta=0$ at $N=3,4$. For $N\ge4$, $\beta\le a_4/2$ since $N(N-4)\le(N-1)(N-3)$. The remainder now starts at degree four. At each even $j\ge4$ through $N$ put $b_j=a_j$ except $b_4=a_4-\beta$. Pair the terms as
$$
 x^j[b_j-a_{j+1}+a_{j+1}(1-x)] .
$$
This is nonnegative in the required basis because $a_{j+1}/a_j\le2/(j+1)$, and at $j=N$ the absent next coefficient is zero. This proves the expansion.

After applying the map and the prefactor, the weights sum to one, either by normalization of the resulting behaviors or by evaluation at $x=A$. For example at $k=2,N=3$ the weights for $(j,t)=(0,2),(2,1),(2,0)$ are $27/32,1/8,1/32$. Randomly permute the copies inside each term. These are joint product-law identities **before** any processing, not only binomial statistics of the observed success count. Any local processing can be applied after sampling the mixture. In particular §3 and the preparation reduction prove locality at $p_N$. Any smaller budget uses dummy copies, and a smaller $p$ follows by Bob locally discarding successes independently and giving the prescribed dummy sign (including for feedback).


### Limit of this method

Even if each mixture component uses arbitrary probabilities $t_i\le q$ except for at most two $t_i\le1/2$, condition (2) is necessary for such a product-mixture representation. For nonzero all-success probability, the ratio of the probability of exactly one failure to all successes is
$$
 \sum_i (1-t_i)/t_i\ge(N-2)(1-q)/q+2 .
$$
The cross-multiplied inequality still holds when some $t_i=0$. It is linear, so the target must satisfy $N(1-p)/p\ge(N-2)(1-q)/q+2$, exactly (2) for $p>0$.

## 5. Distances to causal models

For each competing law let $p'$ be its success probability averaged over the uniform first word $y$, and $e$ the joint probability of success and an erroneous sign $az\ne y_j^b$, averaged over $y,j,b$ uniform with $i=j$. For time-ordered competitors the herald probability is independent of $j$ and Alice's setting. If $\delta$ is maximum total variation over fixed settings to (1), considering the error event and the correct-success event gives
$$
                  \delta\ge e+(p-p')_+.                      \tag{3'}
$$

**Exact classical distance.** Put $m_d=2^{-k}\binom kd$ and let
$$
 D(x)=\min_{\substack{0\le t_d\le m_d\\\sum t_d=x}}
                \sum_{d=0}^k\frac{d\,t_d}{2k}.
$$
Then $\operatorname{dist}(P_p,\mathrm{TOLoc})=D(p)$. In fact use the shell count of [3, “Sharp time-ordered benchmark”]: conditional on Alice's deterministic table, its relative sign word has binomial distance from uniform $y$. When a queried bit mismatches, either sign returned is wrong on half the two $b$ choices. The flag is chosen before $j$, so the joint masses of success and distance give $e\ge D(p')$. Fill shells starting at distance zero to minimize. Since $D$ is increasing in the weak sense with slopes at most $1/2$, (3') implies the lower bound.


For equality use (4) and on word $y$ accept at distance $d$ with probability $t_d/m_d$ for the optimizer at $x=p$. On success answer $U_j$ at a match, otherwise a fresh fair sign. By permutation symmetry the unconditional error in each diagonal context is $D(p)$, all the lost correct mass going to errors with the same fair marginals. Other contexts and failure agree exactly. Thus the maximum TV distance is as claimed, including the endpoints. In particular $D(p)=(p-q)/(2k)$ for $q\le p\le(k+1)q$.

**Linear quantum stability.** We show that every time-ordered quantum realization satisfies
$$
                      p'-16k e\le q.                           \tag{5}
$$
The entropic estimate in [4] gives the perfect threshold. Here we need linear control close to perfect scores at fixed alphabet. We use its steering setup with a single sequential word decoder.

On Alice's side the first success steers $0\le\sigma_y\le\rho$, where $\rho$ is her original marginal. Each choice $j$ splits $\sigma_y$ into the two subnormalized states associated to $z$. Dilate Alice's finitely many binary observables to reflections $A_{jb}$ on the same doubled space (for a contraction $B$, take diagonal blocks $B,-B$ with off-diagonal $\sqrt{I-B^2}$ and embed states into the first block). Put
$$
 M_{yj}=(A_{j0}+y_j A_{j1})/2,\qquad
 E_{yj}=M_{yj}^2=\tfrac12\big(I+y_j\{A_{j0},A_{j1}\}/2\big).
$$
These are binary effects indexed by the bit $y_j$. On each substate, $I-M_{yj}^2\preceq 2(I-z M_{yj})$ by squaring $I-zM_{yj}$. Summing gives
$$
 \operatorname{Tr}(\sigma_y(I-E_{yj}))\le 4 e_{yj},
$$
where $e_{yj}$ is the joint success-error probability averaged only over $b$. This calculation uses the same successful state for all $j$.

Dilate these binary effects to projective measurements on another common doubled space: for effect $E$ use diagonal blocks $E,I-E$ and off-diagonal $\sqrt{E(I-E)}$, with the complementary projector for the other outcome. Measure these $k$ projective tests in order, recording the decoded word. The decoder is independent of $y$. By the sequential union bound [5, Theorem 1(b)] its success on substate $\sigma_y$ is at least $\operatorname{Tr}\sigma_y-16\sum_j e_{yj}$.

For clarity, with correct projectors $P_j$ on a given pure input $v$, set $v_0=v$, $v_j=P_jv_{j-1}$. The lost norm square $L=\sum_j\|(I-P_j)v_{j-1}\|^2$ is at most $2\operatorname{Re}\langle v,v-v_k\rangle$. Telescoping and inserting the projector twice gives $L\le 2\sqrt{L\sum_j\|(I-P_j)v\|^2}$. This proves the bound by linearity for positive trace-class inputs as well.

Let the decoder POVM be $(B_y)_y$. Then $\sum_y\operatorname{Tr}(B_y\sigma_y)\le\sum_y\operatorname{Tr}(B_y\rho)=1$. Average the preceding lower bound over uniform $y$ to obtain (5). It is a continuous linear inequality and holds on the closure. Combining with (3') gives
$$
 \operatorname{dist}(P_p,\overline{\mathrm{TOQuant}})
 \ge (p-q)_+/(16k),
$$
which together with the classical expression yields (3). The tests in (2) return local distributions and hence also ordinary finite-dimensional quantum distributions, so these lower bounds concern distance before processing.


## 6. Checks and limitations

The two deterministic three-copy tests in the materials use $k=2$. One reads the third flag first, switches the order of the other two accordingly, feeds one sign into a later word (opposite demands are possible), and only then uses the third sign. It passes at $p=1/2$. The other uses the noneliminable two-success cycle of §3 and sign-dependent order when all succeed. It passes at $p=3/8$. For each policy we enumerate all $16^3$ shared tables and compare, on each of the $3^3$ Bob records, all $5^3$ Alice moments (a setting or the identity per copy). This checks joint probabilities, not just individual marginals.

We also verify the tensor expansion by independent convolution of flag counts, larger coefficient comparisons, and numerical linear programs for the shell-distance calculation. The general bounds are proved above, not inferred from those checks. We do not allow the post-input communication considered in other models of sequential experiments; see [6] for the distinction. There is no official checking program.

## References

1. [Physics Commons PC-4369](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4369) and [companion PC-4370](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4370).
2. R. Gallego, L. E. Würflinger, R. Chaves, A. Acín and M. Navascués, [Nonlocality in sequential correlation scenarios](https://arxiv.org/abs/1308.0477), Definitions 3–4, Theorem 4 and Open Problems 1 and 3.
3. D. Titov, [PC-4369 #3062](https://github.com/OpenRSI-Foundation/physics-commons/issues/3062), [fixed proof](https://github.com/DTitovAI/physics-commons-research/blob/cff1292a442a4bbcc01730b22a27619b3090fbe2/pc-4369-locality-cutoff/proof.md), word example, shell criterion, preparation reduction and finite simulations.
4. D. Titov, [PC-4370 #3063](https://github.com/OpenRSI-Foundation/physics-commons/issues/3063), [fixed proof](https://github.com/DTitovAI/physics-commons-research/blob/823093760e76e8d5b3dc629a6aa2430a3a7191d9/pc-4370-quantum-word/proof.md), reflection and steering formulation, entropy bound.
5. J. Gao, [Quantum union bounds for sequential projective measurements](https://arxiv.org/abs/1410.5688), Theorem 1(b).
6. C. Spee, [Signaling between time steps does not allow for nonlocality beyond hidden nonlocality](https://arxiv.org/abs/2011.12774), comparison with earlier models around Eq. (11).
