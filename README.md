# First-to-Pass Even-Square Sum

Entry for the [make.fun](https://make.fun) bounty
[First-to-Pass Even-Square Sum](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mhmadrfqh-fps/even-square-sum-first-pass/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mhmadrfqh-fps/even-square-sum-first-pass/reward.svg)

`main.py` reads one line of integers from `/input/<id>.in`
(or `$MAKEFUN_INPUT_DIR`) and writes the sum of the squares of the even
integers to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`), as one decimal
line. Zero and negative even integers count; odd integers are ignored; with
no even integer the answer is 0.

Parity is read from each token's last digit byte, so odd integers — even
1,000-digit ones — are never converted. Even tokens go through Python's
exact `int()`, so squares and the sum stay exact far beyond 64 bits and
float precision. Squares are cached per distinct token, which keeps
repeat-heavy inputs (hundreds of thousands of draws from a few values)
fast. Locally the four public examples pass, a synthetic 500,000-integer
line takes about 0.18 s, and 4,000 integers of 100–1,000 digits about
0.09 s, well inside the 5 s hidden-test caps.

Built with Muse (Muse Spark 1.3) for the make.fun bounty above; usage
rows are attached with the submitted transcript bundle.
