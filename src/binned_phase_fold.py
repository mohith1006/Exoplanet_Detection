import numpy as np
import matplotlib.pyplot as plt
import os
from config import TARGET_NAME

def plot_binned_phase_curve(phase, flux, save_folder):

    # Number of bins
    bins = np.linspace(0, 1, 101)

    # Find which bin each point belongs to
    digitized = np.digitize(phase, bins)

    phase_mean = []
    flux_mean = []

    for i in range(1, len(bins)):

        mask = digitized == i

        if np.sum(mask) > 0:

            phase_mean.append(np.mean(phase[mask]))
            flux_mean.append(np.mean(flux[mask]))

    plt.figure(figsize=(8,5))

    plt.plot(
        phase_mean,
        flux_mean,
        "o-",
        markersize=4
    )

    plt.xlabel("Phase")
    plt.ylabel("Normalized Flux")
    plt.title("Binned Phase-Folded Light Curve")

    #plt.gca().invert_yaxis()

    plt.grid(True)

    os.makedirs(save_folder, exist_ok=True)

    plt.savefig(
        os.path.join(save_folder, "04_phase_folded_binned.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()