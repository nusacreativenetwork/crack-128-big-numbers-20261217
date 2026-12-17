[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/nusacreativenetwork/crack-128-big-numbers-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/nusacreativenetwork/crack-128-big-numbers-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

# Crack 128 Big Numbers — Fastest Python Factorer

Entry for the make.fun bounty "Crack 128 Big Numbers: Fastest Python Factorer"
(free entry, $2 pot, top 3 paid).

`main.py` (Python standard library only, no network) reads a batch of up to
128 integers (each < 2^62) from `/input/<id>.in` — or stdin for the public
sample check — and writes each number's prime factors, non-decreasing, one
line per number, to `/output/<id>.out` (or stdout).

## Method

- Small factors are stripped with primorial-chunk gcds: one C-level `gcd`
  per chunk of 32 primes (sieved to 1000) instead of a Python modulo per
  prime.
- The remainder is classified with deterministic Miller-Rabin for < 2^64
  (7 known bases, built-in `pow`), so prime inputs and prime factors exit
  immediately.
- Composites are split with Pollard-Brent rho (batched gcd, m=128), with a
  perfect-square shortcut and a per-batch result cache.

Verified against all four public kit examples; least CPU time wins.
