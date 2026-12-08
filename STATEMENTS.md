# Statements and check levels

Check levels are written "same-family k / cross-family m". They count the independent adversarial checks recorded for each statement:
- same-family means checkers built on the same model family as the derivers (Claude by Anthropic);
- cross-family means a checker built on a different model family (Gemini by Google).

No statement has been reviewed by a human expert. There is no Lean formalization.

## Part I. B_2 circuit size

Model: fan-in-2 circuits over the full binary basis, every gate charged, constants free. 𝒞_s(n) = {f : C(f) ≤ s}.

| # | Statement | Hypotheses | Check level | Notes |
|---|---|---|---|---|
| A | One distribution D on 𝒞_s(n), s = A_δ(n + q/log(q+2)), with Pr_D[f\|_X = y] ≥ (1−δ)2^(−\|X\|) for all \|X\| ≤ q and all y; total variation ≤ δ against any adaptive q-query algorithm; optimal up to constants | n ≥ 1, 2 ≤ q ≤ 2^n, 0 < δ < 1/2 | same 1 / cross 1 | The cross-family check also derived the explicit converse s ≥ n/16 + q/(48 log(q+2)). |
| B.1 | Adaptive two-sided ε-testers need more than c_1 s log(s+2) queries | 0 < ε ≤ 1/4, s ≥ s_0, 2^n ≥ K s log(s+2) | same 1 / cross 1 | |
| B.2 | The same bound for accepting 𝒞_s(n) (prob ≥ 2/3) versus rejecting a uniformly random function (prob ≥ 1/2) | as B.1 and s ≥ 2A_{1/12} n | same 1 / cross 1 (corrected) | The same-family version omitted s ≥ 2A n. The cross-family check found the two-query counterexample (Remark 3.1), and the hypothesis was added. |
| C | One-sided adaptive tester with O(s log(s+2)/ε) queries; non-adaptive without assumption for n ≤ s^O(1) | s ≥ 1, ε > 0, n ≥ 1 | same 1 / cross 1 | Assumes Blais (STOC 2009), Theorem 1.1. Its statement, including one-sided error, was checked against the original; its proof was not checked. |
| Cor 1 | Θ_ε(s log s), adaptive, one- or two-sided, independent of n | constant ε ∈ (0, 1/4], s ≥ s_0, 2^n ≥ K s log(s+2) | same 1 / cross 1 | Assumes Blais's theorem for the upper bound. |
| Cor 2 | Point-sample certificates of C(f) > s need Ω(s log s) points; distinguishing from random functions with gap γ needs Ω_γ(s log s) queries | s ≥ 2A n (and s ≥ 2A_{γ/2} n for the second part) | same 1 / cross 1 (corrected) | Second part corrected as in B.2. |

## Part II. Multiplicative complexity

Model: XOR–AND circuits, XOR and constants free, AND gates counted. ℳ_s(n) = {f : MC(f) ≤ s}.

| # | Statement | Hypotheses | Check level | Notes |
|---|---|---|---|---|
| 6.2–6.3 | Fourth-moment bound for random affine restrictions, tail lemma | as stated | same 1 / cross 1 | |
| 7.1 | Compression lemma, multiplicative form, d = O(k + log(1/ρ)) | k ≥ 0, 0 < ρ ≤ 1/4 | same 1 / cross 1 | |
| 8.2, 8.3 | Restrictions to dimension d′ = O(k + log(2/ε)) keep distance ≥ 3ε/256 with probability ≥ 0.98 | classes closed under affine pullbacks with Fourier dimension ≤ k | same 1 / cross 1 | |
| T | One-sided non-adaptive tester, O(((s+1)² + (s+1) log(2/ε))/ε) queries | s ≥ 0, 0 < ε ≤ 1/2, all n | same 1 / cross 1 | Unconditional. |
| LB | Non-adaptive two-sided: Ω(S²/ε); adaptive: Ω(S²) | S ≥ 6, 2^(−2S/3−2) ≤ ε ≤ 1/4, n ≥ 8S | same 1 / cross 1 | Assumes Sherstov–Storozhenko (arXiv:2410.20094), Theorem 1.1. Its statement was checked against the original; its proof was not checked. The original's promise is rk = r versus rk = R exactly; the reduction uses that form. |
| Cor LB | Non-adaptive complexity Θ(S²/ε), one- or two-sided | as LB | same 1 / cross 1 | Same assumption. |
| LBad | Adaptive two-sided: more than S/(288ε); with LB, Ω(S² + S/ε) | S ≥ 24, same ε range, n ≥ 8S + 20 | same 1 / cross 1 | Unconditional (the S/ε term). |

## Not claimed

- The ε-dependence of adaptive testing in Part II (between Ω(S² + S/ε) and O(S²/ε)).
- Anything for n < 8S or ε < 2^(−2S/3−2) in Part II's lower bounds, or for 2^n < K s log(s+2) in Part I.
- Circuit lower bounds for explicit functions.
- Priority. In our literature search we did not find the statements marked as such in README.md; for large n, Part I follows from known theorems.
