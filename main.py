import os
import sys
from math import gcd, isqrt

# Primes up to 1000, sieved at import (fast, tiny).
def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(limit + 1) if sieve[i]]

_SMALL = _primes(1000)
# Primorial chunks: product of primes in slices, for one C-level gcd per chunk
# instead of a Python-level modulo per prime.
_CHUNKS = []
for _i in range(0, len(_SMALL), 32):
    _p = 1
    for _q in _SMALL[_i : _i + 32]:
        _p *= _q
    _CHUNKS.append((_p, _SMALL[_i : _i + 32]))

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_brent(n):
    """Return a nontrivial factor of composite n (Brent's rho, batched gcd)."""
    if n % 2 == 0:
        return 2
    y, c, m = 2, 1, 128
    while True:
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        # Degenerate polynomial for this n: retry with the next constant.
        y, c = y + 1, c + 1


def _factor_into(n, out):
    while n > 1:
        if _is_prime(n):
            out.append(n)
            return
        r = isqrt(n)
        if r * r == n:
            _factor_into(r, out)
            _factor_into(r, out)
            return
        d = _pollard_brent(n)
        # Recurse on the smaller side, loop on the larger.
        if d * d > n:
            d = n // d
        _factor_into(d, out)
        n //= d


_cache = {}


def factor_line(x):
    hit = _cache.get(x)
    if hit is not None:
        return hit
    n = x
    out = []
    # Strip small factors with primorial-chunk gcds (C speed), then finish
    # whatever remains with Miller-Rabin + Pollard-Brent.
    for prod, primes in _CHUNKS:
        if n == 1:
            break
        if primes[0] * primes[0] > n:
            break
        g = gcd(n, prod)
        if g == 1:
            continue
        for p in primes:
            while n % p == 0:
                out.append(p)
                n //= p
            if n == 1:
                break
    if n > 1:
        if _is_prime(n):
            out.append(n)
        else:
            _factor_into(n, out)
    out.sort()
    line = " ".join(map(str, out))
    _cache[x] = line
    return line


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    count = nums[0]
    vals = nums[1 : 1 + count]
    return "\n".join(factor_line(v) for v in vals) + "\n"


def main():
    # Graded runs: one file in /input, answer to the matching /output file.
    # Local runs (sample check): stdin -> stdout.
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join("/input", name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
