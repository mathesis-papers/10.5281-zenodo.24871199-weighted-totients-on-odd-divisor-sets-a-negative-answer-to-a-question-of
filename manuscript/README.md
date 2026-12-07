# Weighted totients on odd divisor sets: a negative answer to a question of McCormack and Zelinsky

The note proves `C(S,n) − A(S,n) > log(2)/32` for an odd positive integer `n` and a set `S` of its positive divisors containing `1` and summing to `2n`. This answers McCormack and Zelinsky's Question 34, [arXiv:2312.11661v4](https://arxiv.org/abs/2312.11661v4), §4, p. 15, in the negative.

## Build

Use `tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice. The bibliography is embedded in `note.tex`.

## Mathematical checks

`python3 verify_constants.py` checks the five exceptional totients, the rational coefficients in the logarithmic bound, and the two integer power comparisons. The written proof classifies the exceptions and establishes the quantitative gap for every qualifying divisor set.

In the [Lean file](https://raw.githubusercontent.com/the-omega-institute/trureturing/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Arith/Abundancy/McCormackZelinskyQuestion34.lean), `odd_weight_reverse` proves the strict inequality and `result` proves `¬ claim`, the negative answer to Question 34.

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
