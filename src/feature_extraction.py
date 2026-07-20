import numpy as np

def extract_features(lc, bls_result):
    flux = lc.flux.value

    # Find the index of the strongest transit signal
    best_idx = np.argmax(bls_result.power)

    features = {
        "period": float(bls_result.period[best_idx]),
        "duration": float(bls_result.duration[best_idx]),
        "depth": float(bls_result.depth[best_idx]),
        "snr": float(bls_result.depth_snr[best_idx]),
        "mean_flux": float(np.mean(flux)),
        "std_flux": float(np.std(flux)),
        "num_points": len(flux)
    }

    return features