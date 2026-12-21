import random
from fractions import Fraction

def main():
    rng = random.Random(20166)
    for _ in range(5000):
        # 2SFCA exact supply conservation
        n, m = 4, 3
        P = [Fraction(rng.randint(10, 200), 1) for _ in range(n)]
        S = [Fraction(rng.randint(1, 50), 1) for _ in range(m)]
        w = [[Fraction(rng.randint(1, 10), 10) for _ in range(m)] for _ in range(n)]
        D = [sum(w[i][j] * P[i] for i in range(n)) for j in range(m)]
        R = [S[j] / D[j] for j in range(m)]
        A = [sum(w[i][j] * R[j] for j in range(m)) for i in range(n)]
        assert sum(P[i] * A[i] for i in range(n)) == sum(S)

        # MAUP variance masking + hotspot iff
        P1 = Fraction(rng.randint(10, 300), 1)
        P2 = Fraction(rng.randint(10, 300), 1)
        x1 = Fraction(rng.randint(1, 99), 100)
        x2 = Fraction(rng.randint(1, 99), 100)
        if x1 == x2:
            x2 += Fraction(1, 100)
        xbar = (P1 * x1 + P2 * x2) / (P1 + P2)
        lhs = P1 * (x1 - xbar) ** 2 + P2 * (x2 - xbar) ** 2
        rhs = (P1 * P2 / (P1 + P2)) * (x1 - x2) ** 2
        assert lhs == rhs > 0
        tau = Fraction(rng.randint(10, 90), 100)
        assert (xbar <= tau) == (P1 * (x1 - tau) <= P2 * (tau - x2))

        # Distance decay penalty
        b = Fraction(rng.randint(1, 10), 10)
        d1 = Fraction(rng.randint(0, 20), 1)
        d2 = d1 + Fraction(rng.randint(1, 20), 1)
        w1 = Fraction(1, 1) / (1 + b * d1)
        w2 = Fraction(1, 1) / (1 + b * d2)
        assert w1 - w2 == b * (d2 - d1) / ((1 + b * d1) * (1 + b * d2)) > 0

    # Exact Lean RatQ witness
    P1, P2, x1, x2, tau = Fraction(100), Fraction(300), Fraction(9, 10), Fraction(1, 10), Fraction(1, 2)
    xbar = (P1 * x1 + P2 * x2) / (P1 + P2)
    assert x1 > tau and xbar <= tau
    assert P1 * (x1 - xbar) ** 2 + P2 * (x2 - xbar) ** 2 == Fraction(48)
    print("HLTH-20166 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
