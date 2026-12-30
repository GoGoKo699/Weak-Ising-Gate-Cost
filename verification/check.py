"""Small-register checks for the weak remote ZZ layer, Python standard library."""
from cmath import exp
from itertools import product
from math import cos, sin, log1p, expm1, prod


def mean(values):
    return sum(values) / len(values)


def reflect(values):
    """Reflect about the uniform index state."""
    common = 2 * mean(values)
    return [common - x for x in values]


def evolve(phases):
    """Return the full final index in units of 1/sqrt(m) per component."""
    vector = reflect(phases)
    vector = [x.conjugate() * y for x, y in zip(phases, vector)]
    return [-x * y for x, y in zip(phases, reflect(vector))]


def average_over_lists(m=4):
    """Check every m-term sample for two data pairs, including ±I padding."""
    c, s = cos(0.25), sin(0.25)
    pad = (1 - (c + s)**2 / 2) / 2
    weights = [c*c/2, c*s/2, c*s/2, s*s/2, pad, pad]
    assert min(weights) > 0 and abs(sum(weights) - 1) < 1e-12
    for z, w in product((-1, 1), repeat=2):
        vals = [1, 1j*z, 1j*w, -z*w, 1, -1]
        a = exp(0.25j * (z + w)) / 2
        assert abs(a - sum(x*p for x, p in zip(vals, weights))) < 1e-12
        second = sum(x*x*p for x, p in zip(vals, weights))
        expectation = success = mass = 0
        for indices in product(range(len(vals)), repeat=m):
            probability = prod(weights[i] for i in indices)
            phases = [vals[i] for i in indices]
            vector = evolve(phases)
            assert abs(mean([abs(x)**2 for x in vector]) - 1) < 1e-12
            amplitude = mean(vector)
            x = mean(phases)
            assert abs(amplitude - (3 - 4*abs(x)**2)*x) < 1e-12
            mass += probability
            expectation += probability * amplitude
            success += probability * abs(amplitude)**2
        # Ordered triples in A A* A. Distinct, adjacent equalities or
        # all equal, and the nonadjacent equality contribute separately.
        cubic = ((m-1)*(m-2)*a*abs(a)**2 + (2*m-1)*a
                 + (m-1)*second*a.conjugate()) / m**2
        assert abs(mass - 1) < 1e-12
        assert abs(expectation - (3*a - 4*cubic)) < 1e-12
        assert abs(expectation)**2 <= success < 1 - 1e-3
        print(f"ZZ signs {(z,w)}, mean amplitude error "
              f"{abs(expectation - 2*a):.6f}, other outcomes {1-success:.6f}")


def lower_bound():
    for bits in (10, 16, 20):
        n = 2**bits
        eps = 1/n
        m = n // 128
        g = n // m
        p = sin(g/n)**2
        lost = (m // 2) * p * (1-p)**(m-1)
        assert lost >= 1/(64*m) > eps
        print(f"{m} logical blocks, missed singleton mass / error ≥ {lost/eps:.3f}")
    n = 2**28
    lost_without_grouping = -expm1(n * log1p(-sin(1/n)**2))
    assert 0 < lost_without_grouping < 2**-10
    print(f"Ungrouped rank-one tail at n={n} is {lost_without_grouping:.3g}")


if __name__ == "__main__":
    average_over_lists()
    lower_bound()
