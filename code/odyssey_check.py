"""Recompute the MathOdyssey (protagolabs/odyssey-math) findings.
Run from anywhere; needs numpy, scipy, sympy. No dataset download needed:
each check restates the problem from final-odyssey-math-with-levels.jsonl."""
import itertools, math
from scipy import stats, integrate

# Problem_48: p+q+r=1000 primes, remainder of p^2 q^2 r^2 mod 48
from sympy import primerange, isprime
rems = {(4 * q * q * (998 - q) ** 2) % 48 for q in primerange(3, 998) if isprime(998 - q)}
print("48:", rems)  # {4}

# Problem_108: min perimeter of a parallelogram with AB, AC, AD, BD distinct integers
best = None
for a in range(1, 40):
    for d in range(1, 40):
        for c in range(1, 80):
            b2 = 2 * (a * a + d * d) - c * c
            b = math.isqrt(b2) if b2 > 0 else 0
            if b * b != b2 or len({a, c, d, b}) < 4:
                continue
            if a + d > c > abs(a - d) and a + d > b > abs(a - d):
                p = 2 * (a + d)
                best = min(best or p, p)
print("108:", best)  # 30

# Problem_287: y' = (y-1)/x^3
import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
print("287:", sp.dsolve(sp.Eq(y(x).diff(x), (y(x) - 1) / x**3)))  # y = C*exp(-1/(2x^2)) + 1

# Problem_361: P(at most 30 of 300 bricks break at force 190), min force ~ N(195, 16)
p = stats.norm.cdf(190, 195, 4)
print("361:", stats.binom.cdf(30, 300, p))  # 0.4205

# Problem_364: E|X - ln 2|, X ~ Exp(1)
print("364:", integrate.quad(lambda t: abs(t - math.log(2)) * math.exp(-t), 0, 60)[0])  # 0.6931

# Problems 212-214, 249, 250
print("212:", math.log(1 / 64, 4), math.log(625, 5))
print("213:", 2658 * math.exp(0.09 * 15), "annual:", 2658 * 1.09**15)
print("214:", math.log(21337.85 / 8589) / 0.07, "annual:", math.log(21337.85 / 8589) / math.log(1.07))
print("249:", math.acos(0.5), math.pi / 3)
print("250:", [t for t in (math.pi / 6, 11 * math.pi / 6, math.pi / 3, 2 * math.pi / 3) if abs(2 * math.sin(t) - math.sqrt(3)) < 1e-12])

# Other issues
def v5f(n):
    s = 0
    while n:
        n //= 5; s += n
    return s
print("2 (as written 5^{25l}):", [l for l in range(1, 20000) if v5f(12504 * l) - v5f(4 * l) == 25 * l][:1],
      "(with 5^{3125l}):", [l for l in range(1, 20000) if v5f(12504 * l) - v5f(4 * l) == 3125 * l][:1])
print("28 (x^y - y^x = x y^2 - 19):", [(a, b) for a in primerange(2, 200) for b in primerange(2, 200) if a**b - b**a == a * b * b - 19])
print("28 (as written x^2 - y^2):", [(a, b) for a in range(1, 500) for b in range(1, 500) if a * a - b * b == a * b * b - 19])
print("34 (as written):", (pow(1990, 19911992, 1991) + pow(1992, 19911990, 1991)) % 1991)
print("59 discriminant at x0 = sqrt(2)/2:", (32 * math.sqrt(2)) ** 2 - 4 * 29 * 19)
