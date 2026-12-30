"""Finite checks for the variable-consumption catalyst. Python standard library."""
from math import cos, sin, log, log2, sqrt
from itertools import product

def check():
    for theta in (1 / 16, 1 / 4, 1 / 2):
        for a, b, z in product((-1, 1), repeat=3):
            amp = (cos(theta) + 1j * a * b * z * sin(theta)) / 2
            assert abs(abs(amp)**2 - .25) < 1e-14
            if a * b < 0:
                amp *= cos(2 * theta) + 1j * z * sin(2 * theta)
            assert abs(2 * amp - cos(theta) - 1j * z * sin(theta)) < 1e-14

    for a in range(1, 32):
        # Log of the Schmidt-weight sum divided by the number of uses.
        alpha = .75
        per_use = 2 * (1 - alpha) * log(2)
        for j in range(a):
            x = 2.**(j - a)
            per_use += 2 / x * log(cos(x)**1.5 + sin(x)**1.5)
        bound = 2 / (sqrt(2) - 1) + 2 * (1 - alpha) * log(2)
        assert per_use <= bound < .25 * 32 - 2

    for m in (32, 128, 512):
        q = sin(1)**2
        h = m // 2
        assert log2(.5) - h * log2(q) > .2 * m
    print("Signed rotations, compression exponent and rank test passed.")

if __name__ == "__main__":
    check()
