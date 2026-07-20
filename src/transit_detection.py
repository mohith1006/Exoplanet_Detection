from astropy.timeseries import BoxLeastSquares
import matplotlib.pyplot as plt
import numpy as np
from config import *
import os 

def detect_transits(lc, save_folder):

    # Extract arrays from the already processed light curve
    time = lc.time.value
    flux = lc.flux.value

    durations = np.linspace(MIN_DURATION, MAX_DURATION, NUM_DURATIONS)
    periods = np.linspace(MIN_PERIOD, MAX_PERIOD, NUM_PERIODS)

    bls = BoxLeastSquares(time, flux)

    result = bls.power(periods, durations)

    best_idx = np.argmax(result.power)

    best_period = result.period[best_idx]
    best_duration = result.duration[best_idx]
    best_depth = result.depth[best_idx]
    best_snr = result.depth_snr[best_idx]

    print("\n===== Transit Detection Results =====")
    print(f"Best Period     : {best_period:.4f} days")
    print(f"Transit Duration: {best_duration:.4f} days")
    print(f"Transit Depth   : {best_depth:.6f}")
    print(f"SNR             : {best_snr:.4f}")

    plt.figure(figsize=(10,4))
    plt.plot(result.period, result.power)
    plt.xlabel("Period (days)")
    plt.ylabel("BLS Power")
    plt.title("Box Least Squares Period Search")
    plt.grid(True)

    os.makedirs(save_folder, exist_ok=True)

    plt.savefig(
    os.path.join(save_folder, "02_bls_periodogram.png"),
    dpi=300,
    bbox_inches="tight"
    )

    plt.show()

    return lc, result