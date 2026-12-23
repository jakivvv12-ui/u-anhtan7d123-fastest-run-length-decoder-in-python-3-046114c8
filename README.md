# Fastest Run-Length Decoder in Python 3.13

Entry for the make.fun bounty
[u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/jakivvv12-ui/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/jakivvv12-ui/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

`main.py` reads the single RLE line from `/input/<id>.in` (honoring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`) and writes the decoded string plus
one LF to `/output/<id>.out`. It splits letters from counts with
`bytes.translate` + `split`, converts counts with `map(int, ...)`, and expands
each run with bytes multiplication — no regular expressions, standard library
only.

License: MIT (see `LICENSE`).
