import numpy as np
import matplotlib.pyplot as plt
import os
from config import TARGET_NAME

def phase_fold_lightcurve(lc, bls_result, save_folder):

    time = lc.time.value
    flux = lc.flux.value

    # Best period from previous BLS result
    best_idx = np.argmax(bls_result.power)

    best_t0 = bls_result.transit_time[best_idx]
    best_period = bls_result.period[best_idx]
    
    # Fold around the transit centre
    phase = ((time - best_t0 + 0.5 * best_period) / best_period) % 1.0
    
    sort_idx = np.argsort(phase)
    
    phase = phase[sort_idx]
    flux = flux[sort_idx]

    plt.figure(figsize=(8,5))
    plt.scatter(phase, flux, s=2)
    plt.xlabel("Phase")
    plt.ylabel("Normalized Flux")
    plt.title(f"Phase Folded TESS Light Curve\nBest Period = {best_period:.4f} days")
    #plt.gca().invert_yaxis()

    os.makedirs(save_folder, exist_ok=True)

    plt.savefig(
        os.path.join(save_folder, "03_phase_folded_curve.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    return phase, flux