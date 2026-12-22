# Your Phone at 3%: A One-Line Comedy Contest

![make.fun badge](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)
![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rizalarkana77/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rank.svg)
![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rizalarkana77/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/reward.svg)

Entry for the make.fun competition
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b).

One line (117 of 140 characters), spoken by the dying phone:

> I'm at 3%: tell my charger I loved it, tell your ex the 2 a.m. texts were me, and screenshot this - I'm the will now.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line
before writing: single line, at most 140 characters, no stray
whitespace, and all four last-wish beats present in order --
the 3% reading, the charger farewell, the 2 a.m. confession,
and the will punchline last. It then writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`)
atomically via a staging file and rename, and reads the result
back byte-exact. Deterministic: identical bytes every run, no
clock, no randomness, no network.

## License

MIT -- see [LICENSE](LICENSE).
