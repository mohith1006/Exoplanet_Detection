import matplotlib.pyplot as plt
import os
from config import TARGET_NAME 

def preprocess_lightcurve(lc):
    """
    Preprocess the TESS light curve.
    """

    # Remove missing values
    clean_lc = lc.remove_nans()

    # Remove long-term trends
    flat_lc = clean_lc.flatten(window_length=401)

    # Normalize flux
    norm_lc = flat_lc.normalize()

    return clean_lc, flat_lc, norm_lc


def compare_plots(raw, processed, save_folder):
    """
    Compare raw and processed light curves.
    """

    plt.figure(figsize=(12,6))

    plt.subplot(2,1,1)
    raw.plot(ax=plt.gca(), color='black')
    plt.title("Raw TESS Light Curve")

    plt.subplot(2,1,2)
    processed.plot(ax=plt.gca(), color='blue')
    plt.title("Processed (Detrended + Normalized)")

    plt.tight_layout()
    os.makedirs(save_folder, exist_ok=True)

    plt.savefig(
    os.path.join(save_folder, "01_preprocessing_comparison.png"),
    dpi=300,
    bbox_inches="tight"
    )
    plt.show()
    