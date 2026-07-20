import numpy as np


def analyze_shape(phase, flux):

    # Lowest point
    min_flux = np.min(flux)

    # Transit depth
    depth = 1 - min_flux

    # Width at half depth
    half_threshold = 1 - depth / 2
    half_mask = flux < half_threshold
    half_width = np.sum(half_mask)

    # Width near bottom (80% depth)
    bottom_threshold = 1 - depth * 0.8
    bottom_mask = flux < bottom_threshold
    bottom_width = np.sum(bottom_mask)

    # Width as fraction of total observations
    width = half_width / len(flux)

    # Symmetry
    left = flux[:len(flux)//2]
    right = flux[len(flux)//2:]

    symmetry = abs(np.mean(left) - np.mean(right))

    # -------------------------
    # Transit Shape
    # -------------------------

    if half_width == 0:
        shape = "Unknown"

    else:

        ratio = bottom_width / half_width

        if ratio > 0.6:
            shape = "U-shaped"

        elif ratio > 0.3:
            shape = "Intermediate"

        else:
            shape = "V-shaped"

    return {

        "depth": depth,
        "width": width,
        "symmetry": symmetry,
        "shape": shape
    }