#!/usr/bin/env python3
"""Check the finite signal–idler protocol against the full number sectors."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal, svdvals, toeplitz
from scipy.special import entr
from scipy.stats import poisson

from pump_model import time_gain


def exact_amplitudes(alpha, tau, cutoff):
    """Keep entire invariant sectors and drop only the initial Poisson tail."""
    amplitudes = np.zeros((cutoff + 1, cutoff + 1), dtype=complex)
    amplitudes[0, 0] = np.sqrt(poisson.pmf(0, alpha**2))
    for sector in range(1, cutoff + 1):
        pairs = np.arange(sector + 1)
        couplings = (pairs[:-1] + 1) * np.sqrt(sector - pairs[:-1])
        energies, modes = eigh_tridiagonal(np.zeros(sector + 1), couplings)
        # Conjugating the Hermitian Jacobi evolution by i**pairs gives
        # the real skew generator in the original number basis.
        evolved = (1j) ** pairs * (modes @ (np.exp(-1j * tau * energies) * modes[0]))
        amplitudes[sector - pairs, pairs] = np.sqrt(poisson.pmf(sector, alpha**2)) * evolved
    return amplitudes


def singlet_fraction(amplitudes, width):
    fraction = 0.0
    for start in range(0, amplitudes.shape[1], width):
        coherent_bin_sum = amplitudes[:, start : start + width].sum(axis=1)
        fraction += np.linalg.norm(coherent_bin_sum) ** 2 / width
    return float(fraction)


def comparison_fraction(alpha, gain, width):
    levels = np.arange(width)
    weights = np.tanh(gain) ** levels
    overlap = toeplitz(np.exp(-(levels**2) / (8 * alpha**2)))
    return float(weights @ overlap @ weights / (width * (weights @ weights)))


def oscillator_entropy(mean):
    return float((np.log1p(mean) + mean * np.log1p(1 / mean)) / np.log(2))


def exact_check():
    samples = []
    expected = (0.98293214, 0.98079422, 0.97989126)
    for alpha, benchmark in zip((4, 8, 16), expected, strict=True):
        gain, tau = time_gain(alpha, alpha**0.25)
        cutoff = alpha**2 + 12 * alpha + 30
        tail = poisson.sf(cutoff, alpha**2)
        amplitudes = exact_amplitudes(alpha, tau, cutoff)
        assert tail < 2e-35
        np.testing.assert_allclose(np.linalg.norm(amplitudes) ** 2, 1, rtol=0, atol=1e-10)
        np.testing.assert_allclose(amplitudes.imag, 0, rtol=0, atol=1e-10)
        assert singlet_fraction(amplitudes, 1) > 1 - 1e-10
        fractions = {
            str(width): {
                "dynamics": singlet_fraction(amplitudes, width),
                "number_marking": comparison_fraction(alpha, gain, width),
            }
            for width in (alpha // 2, alpha, 2 * alpha)
        }
        np.testing.assert_allclose(fractions[str(alpha)]["dynamics"], benchmark, rtol=0, atol=1e-7)
        assert fractions[str(alpha // 2)]["dynamics"] > fractions[str(alpha)]["dynamics"]
        assert fractions[str(alpha)]["dynamics"] > fractions[str(2 * alpha)]["dynamics"]
        pair_probabilities = np.sum(abs(amplitudes) ** 2, axis=0)
        pump_eigenvalues = svdvals(amplitudes) ** 2
        pair_entropy = np.sum(entr(pair_probabilities)) / np.log(2)
        pump_entropy = np.sum(entr(pump_eigenvalues)) / np.log(2)
        samples.append({
            "pump_amplitude": alpha,
            "sector_cutoff": cutoff,
            "omitted_initial_probability": float(tail),
            "singlet_fractions": fractions,
            "pair_entropy_bits": float(pair_entropy),
            "pump_entropy_bits": float(pump_entropy),
            "coherent_information_bits": float(pair_entropy - pump_entropy),
        })
    np.testing.assert_allclose(
        [row["coherent_information_bits"] for row in samples],
        [3.38426904, 4.37866143, 5.39309560],
        rtol=0,
        atol=1e-7,
    )
    return samples


def kernel_check():
    alpha = 8
    levels = np.arange(8 * alpha)
    kernel = toeplitz(np.exp(-(levels**2) / (8 * alpha**2)))
    spectrum = np.linalg.eigvalsh(kernel)
    # A Gaussian integral bounds the positive tail of the row sum.
    distances = np.arange(1, 16 * alpha)
    row_sum = 1 + 2 * np.exp(-(distances**2) / (8 * alpha**2)).sum()
    upper_bound = row_sum + 2 * quad(
        lambda x: np.exp(-x**2 / (8 * alpha**2)), distances[-1], np.inf
    )[0]
    assert spectrum[0] > -1e-12
    assert spectrum[-1] < upper_bound
    return {
        "kernel_dimension": int(levels.size),
        "maximum_eigenvalue": float(spectrum[-1]),
        "row_sum_upper_bound": float(upper_bound),
    }


def limit_check():
    alpha = 640
    gain, _ = time_gain(alpha, alpha**0.25)
    width_samples = []
    for width in (alpha // 2, alpha, 2 * alpha):
        c = width / alpha
        limit = 2 * quad(lambda u: (1 - u) * np.exp(-c**2 * u**2 / 8), 0, 1)[0]
        finite = comparison_fraction(alpha, gain, width)
        assert abs(finite - limit) < 0.001
        width_samples.append({"width_over_amplitude": c, "limit": limit, "comparison": finite})
    entropy_bounds = []
    for alpha in (32, 128, 512):
        lam = alpha**0.25
        gain, _ = time_gain(alpha, lam)
        mean = np.sinh(gain) ** 2
        q = mean / (1 + mean)
        distances = np.arange(1, 24 * alpha)
        purity = (1 + 2 * np.sum(q**distances * np.exp(-(distances**2) / (4 * alpha**2)))) / (
            1 + 2 * mean
        )
        lower = -np.log2(purity)
        mean_after_squeeze = np.sqrt(1 + mean * (1 + mean) / alpha**2) / 2 - 0.5
        upper = oscillator_entropy(mean_after_squeeze)
        assert lower <= upper
        assert abs(lower - np.log2(lam)) < 1.0
        assert abs(upper - np.log2(lam)) < 2.0
        entropy_bounds.append({"pump_amplitude": alpha, "lower_bits": lower, "upper_bits": upper})
    return {"bin_fidelity": width_samples, "pump_entropy": entropy_bounds}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = {
        "status": "PASS",
        "test_groups": 3,
        "exact_number_sectors": exact_check(),
        "kernel": kernel_check(),
        "limits": limit_check(),
    }
    with args.output.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2, allow_nan=False)
        file.write("\n")


if __name__ == "__main__":
    main()
