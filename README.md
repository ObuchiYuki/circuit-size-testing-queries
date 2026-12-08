# Query Complexity of Testing Small Circuits over F_2

**Testing whether f: F_2^n → F_2 has a fan-in-2 circuit of size at most s (full binary basis, every gate charged) takes Θ_ε(s log s) adaptive queries for constant ε, for every n with 2^n ≥ K·s·log(s+2) (the upper bound assumes Blais's junta-testing theorem). Testing multiplicative complexity at most s takes O(((s+1)² + (s+1)·log(2/ε))/ε) non-adaptive queries, which is Θ(S²/ε) for non-adaptive testers in a parameter range, assuming the Sherstov–Storozhenko rank lower bound.**

[![verify](https://github.com/ObuchiYuki/circuit-size-testing-queries/actions/workflows/verify.yml/badge.svg)](https://github.com/ObuchiYuki/circuit-size-testing-queries/actions/workflows/verify.yml)

**Author:** Yuki Obuchi  
**First published:** 2026-12-08  
**Status:** research note (not peer-reviewed). The proofs are on paper only; there is no Lean formalization. Each result was checked by AI models of two different families. Two results assume a published external theorem, named below.

## Setting

A tester gets query access to f: F_2^n → F_2. It must accept every function in the class with probability at least 2/3 and reject every function that is ε-far from the class (relative Hamming distance at least ε) with probability at least 2/3. One-sided testers always accept members. Only queries are counted; the upper bounds enumerate circuits and are not efficient.

Two circuit models:

- **B_2 circuit size (Part I).** Gates of fan-in 2 computing any of the 16 binary functions, unrestricted fan-out and depth, one output, constants free, every gate charged (including XOR and NOT). C(f) is the least number of gates; 𝒞_s(n) = {f : C(f) ≤ s}.
- **Multiplicative complexity (Part II).** XOR–AND circuits: AND gates of fan-in 2 whose inputs are affine in the inputs and earlier gates; XOR and constants free. MC(f) is the least number of AND gates; ℳ_s(n) = {f : MC(f) ≤ s}.

## Results

| | Statement | Assumes |
| :--- | :--- | :--- |
| **Theorem A** | For n ≥ 1, 2 ≤ q ≤ 2^n, 0 < δ < 1/2: one distribution D on 𝒞_s(n), s = A_δ·(n + q/log(q+2)), such that every set X of l ≤ q points and every labelling y has Pr_D[f\|_X = y] ≥ (1−δ)·2^(−l). So every adaptive q-query algorithm sees D within total variation δ of a uniformly random function. The size is optimal up to constants. | nothing |
| **Theorem B** | For 0 < ε ≤ 1/4, s ≥ s_0, 2^n ≥ K·s·log(s+2): every adaptive two-sided ε-tester for 𝒞_s(n) makes more than c_1·s·log(s+2) queries. This includes the range s ≥ n. If also s ≥ 2A_{1/12}·n, the same holds for distinguishing 𝒞_s(n) from a uniformly random function. | nothing |
| **Theorem C** | For s ≥ 1, ε > 0, all n: a one-sided adaptive ε-tester for 𝒞_s(n) with O(s·log(s+2)/ε) queries. For n ≤ s^O(1), a one-sided non-adaptive tester without the assumption. | Blais's theorem |
| **Corollary 1** | For constant ε ∈ (0, 1/4], s ≥ s_0, 2^n ≥ K·s·log(s+2): adaptive query complexity Θ_ε(s log s), one-sided or two-sided, independent of n. | Blais's theorem |
| **Theorem T** | For s ≥ 0, 0 < ε ≤ 1/2, all n: a one-sided non-adaptive ε-tester for ℳ_s(n) with O(((s+1)² + (s+1)·log(2/ε))/ε) queries. | nothing |
| **Theorem LB** | For S ≥ 6, 2^(−2S/3−2) ≤ ε ≤ 1/4, n ≥ 8S: non-adaptive two-sided ε-testers for ℳ_S(n) need Ω(S²/ε) queries, adaptive ones Ω(S²). With Theorem T: non-adaptive complexity Θ(S²/ε) in this range. | Sherstov–Storozhenko |
| **Theorem LBad** | For S ≥ 24, the same ε range, n ≥ 8S + 20: adaptive two-sided ε-testers for ℳ_S(n) need more than S/(288ε) queries; with Theorem LB, Ω(S² + S/ε). | nothing |

External theorems (statements checked against the originals; their proofs were not checked here):
- Blais, *Testing juntas nearly optimally*, STOC 2009, Theorem 1.1: k-juntas can be ε-tested with O(k/ε + k log k) queries, with one-sided error.
- Sherstov and Storozhenko, *The communication complexity of approximating matrix rank*, arXiv:2410.20094, Theorem 1.1: distinguishing rk(A+B) = r from rk(A+B) = R over a finite field 𝔽 needs Ω(1 + r² log|𝔽|) communication, even with error 1/4 and quantum protocols.

## The ideas

- **Theorem A** compresses the input space with one random linear map, then peels the q points through geometrically shrinking random linear buckets. Each level carries a uniformly random truth table, implemented by Lupanov's construction. On the peeling event a rank lemma makes the labels of any q points exactly uniform. Everything is charged, and the total size is O(n + q/log q).
- **Theorem B** applies Theorem A on n_0 = min(n, Θ(s)) variables and pads. A uniformly random function on n_0 variables is far from 𝒞_s by counting. Padding keeps distances.
- **Theorem C** runs Blais's junta tester, randomly identifies and negates variables down to O(s²) of them, and compares a sample against all circuits of size s.
- **Theorem T** restricts f to a random affine subspace of dimension O(s + log(1/ε)) and compares against all small XOR–AND circuits there. The key step is a compression lemma (Lemma 7.1): a random linear map to dimension O(k + log(1/ρ)) keeps every k-dimensional subspace's mass at most 1 − ρ/2, given it was at most 1 − 2ρ before.
- **Theorem LB** reduces from the rank problem. The hard functions are q_M(x, y)·w_1⋯w_t composed with a random affine bijection. The quadratic part gives S², and hiding it on a random affine subspace of codimension t = log(1/(4ε)) gives the factor 1/ε for non-adaptive testers.

[PROOF.md](PROOF.md) has the full proofs. [STATEMENTS.md](STATEMENTS.md) lists each statement with its check level.

## Where this sits

- **Other circuit models.** The literature on testing circuit size [Diakonikolas et al. 2007; Chakraborty, García-Soriano, Matsliah 2011; Bshouty 2020] uses circuits with AND/OR/NOT gates of unbounded fan-in. There the best bounds we found are Õ(s²/ε) queries and s^Ω(1) (Alon, Blais, Chakraborty, García-Soriano, Matsliah). This note does not touch that gap.
- **Part I for large n is essentially known.** In the fan-in-2 full-basis model, size-s functions are (s+1)-juntas. For n larger than about s², Θ(s log s) for constant ε follows from known theorems: a lower bound from Sağlam's k-Hamming-distance bound (FOCS 2018) with the reduction of Blais, Brody and Matulef, and an upper bound O(s log s/ε²) from Chakraborty, García-Soriano and Matsliah. We did not find this stated for this model.
- **What the known route does not give.** That route gives only O(n) when n ≤ s, and nothing when s ≥ n − 1. In our literature search we did not find the following: the single-distribution form of Theorem A, the Ω(s log s) lower bound for small n (in particular s ≥ n), or the one-sided O(s log(s+2)/ε) form of Theorem C. The size bound of Theorem A matches the classical bound of Andreev, Clementi and Rolim (1997) for computing one given partial function.
- **Part II.** In our literature search we did not find a polynomial upper bound for testing multiplicative complexity at most s, nor a matching non-adaptive bound Θ(S²/ε). The tester follows the standard compress-then-compare pattern. A compression lemma with additive error is in Chen (arXiv:2609.25816). The lower bound combines a known kind of communication reduction with padding.
- **Literature search.** We searched arXiv, ECCC, publisher pages, citation lists and the general web (December 2026). This does not establish priority, and the results may be known to experts.

## Scope

- These are statements about query complexity. They are not circuit lower bounds for explicit functions. Corollary 2 in PROOF.md limits only procedures that look at point values.
- Corollary 1 is for constant ε: the upper bound has 1/ε and the lower bound does not. In Part II the adaptive bounds Ω(S² + S/ε) and O(S²/ε) do not match.
- Part I says nothing when 2^n < K·s·log(s+2), and Theorem C needs s ≥ 1. The second sentence of Theorem B fails without a hypothesis like s ≥ C·n: PROOF.md, Remark 3.1, has a two-query counterexample.
- The constants (A_δ, s_0, K, c_1, c) are not optimized.
- Part I is for the full binary basis with all gates charged. It does not cover bases that charge negations separately, monotone circuits, formulas, or unbounded fan-in.
- PROOF.md, Section 12, lists every qualification.

## Verifier

There is no Lean formalization; the proofs are on paper only. [verify.py](verify.py) uses only the Python standard library (3.10+). It checks:
- the numerical inequalities and parameter conditions used in the proofs, with exact rational arithmetic, on the stated ranges or finite grids;
- small instances by brute force:
  - the counting bound and the relevant-variable bound for all small B_2 circuits;
  - the two-query counterexample;
  - the distribution of Theorem A, exactly for n = 2 and by sampling for larger n;
  - the fourth-moment identity;
  - the bent-function and polar-rank facts;
  - the coefficient distribution in the adaptive lower bound.

It checks small cases, not the theorems.

```sh
python3 verify.py          # about 10 seconds
python3 verify.py --deep   # larger brute-force instances
```

## How it was checked

- The derivations were developed with AI assistance (Claude by Anthropic).
- Each result was checked by AI models of two different families: an adversarial check by the same family, and an independent cross-family check by Gemini (Google).
  - In Part I, the cross-family check found one error in the second sentence of Theorem B and in Corollary 2. It gave the counterexample of Remark 3.1, and the hypothesis s ≥ 2A·n was added.
  - The other steps passed with wording corrections.
- No human expert has reviewed the proofs, and the note is not peer-reviewed.

## How to cite

Use GitHub's "Cite this repository" button, or see [CITATION.cff](CITATION.cff).

> Yuki Obuchi. *Query Complexity of Testing Small Circuits over F_2.* Research note, 2026. https://github.com/ObuchiYuki/circuit-size-testing-queries

## License

Code (`verify.py`): [MIT](LICENSE). Text (README, PROOF.md, STATEMENTS.md, `paper/`): [CC BY 4.0](LICENSE-docs).
