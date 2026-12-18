# PC-4369 · An inverse-copy separation for operational locality

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each.

[Paper](proof.pdf) · [Source](submission/proof.md) · [Log](log.md) · [Selected technical actions](trace/actions.jsonl) · [Test output](check_output.txt)

The two-bit example at p=N/(4(N−1)) passes every allowed ordinary Bell test using at most N copies, N≥2. Its distance to time-ordered locality in maximum-input total variation is exactly 1/(16(N−1)). For a recursive class of feedback protocols the sharp threshold at any copy budget is one half. This partial solution does not give a single example passing every unrestricted finite test.

## Reproduce

With Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1 (HiGHS):

```sh
python3 -B submission/mixture.py
python3 -B submission/trial.py
```

The first checks nonnegative weights, flag convolutions and the limiting ratio with rational arithmetic, and compares to a numerical linear program for the distance. The second enumerates two three-copy policies. For the cycling policy it executes the ordinary copy on every counterfactual branch to obtain the actual queried label. The test checks all subset moments, not just individual answers. These finite checks supplement the proof. There is no official checker.

With Pandoc and TeX Live:
```sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V fontfamily:newtxtext -V colorlinks=true
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature, proofs, calculations, code and writing. The timestamped technical selection includes research milestones, source excerpts, draft proofs, test fragments, failures and abbreviated outputs. It omits private and unrelated content and is not a full transcript.

## Sources

1. [Physics Commons PC-4369](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4369) and [companion PC-4370](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4370).
2. R. Gallego, L. E. Würflinger, R. Chaves, A. Acín and M. Navascués, [Nonlocality in sequential correlation scenarios](https://arxiv.org/abs/1308.0477), Definitions 3–4, Theorem 4 and Open Problems 1 and 3.
3. D. Titov, [PC-4369 #3062](https://github.com/OpenRSI-Foundation/physics-commons/issues/3062), [fixed proof](https://github.com/DTitovAI/physics-commons-research/blob/cff1292a442a4bbcc01730b22a27619b3090fbe2/pc-4369-locality-cutoff/proof.md), word example, shell criterion, preparation reduction and finite simulations.
4. D. Titov, [PC-4370 #3063](https://github.com/OpenRSI-Foundation/physics-commons/issues/3063), [fixed proof](https://github.com/DTitovAI/physics-commons-research/blob/823093760e76e8d5b3dc629a6aa2430a3a7191d9/pc-4370-quantum-word/proof.md), reflection and steering formulation, entropy bound.
5. J. Gao, [Quantum union bounds for sequential projective measurements](https://arxiv.org/abs/1410.5688), Theorem 1(b).
6. C. Spee, [Signaling between time steps does not allow for nonlocality beyond hidden nonlocality](https://arxiv.org/abs/2011.12774), comparison with earlier models around Eq. (11).
