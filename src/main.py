from lightkurve import search_lightcurve
from preprocess import preprocess_lightcurve, compare_plots
from feature_extraction import extract_features
from transit_detection import detect_transits
from phase_fold import phase_fold_lightcurve
from shape_analysis import analyze_shape
from classifier import classify_candidate
from validation import (validate_candidate, save_validation_result)
from report import generate_report
from config import *
from binned_phase_fold import plot_binned_phase_curve
import pandas as pd
import os


def run_pipeline(target_name, tic_id, sector, expected_class, published_period):

    print("Downloading TESS light curve...")

    lc = (
        search_lightcurve(
            tic_id,
            mission=MISSION,
            author=AUTHOR,
            sector=sector
        )
        .download()
    )

    print("Download successful!")

    raw, flat, processed = preprocess_lightcurve(lc)
    compare_plots(raw, processed, f"output/plots/{target_name.replace(' ', '_')}")

    processed_lc, bls_result = detect_transits(processed, f"output/plots/{target_name.replace(' ', '_')}")  # Assuming detect_transits is defined elsewhere


    features = extract_features(processed_lc, bls_result)  # Assuming bls_result is obtained from transit detection
    phase, flux = phase_fold_lightcurve(processed_lc, bls_result, f"output/plots/{target_name.replace(' ', '_')}")
    plot_binned_phase_curve(phase, flux, f"output/plots/{target_name.replace(' ', '_')}")

    print("\n===== Feature Extraction Results =====")
    for k, v in features.items():
        print(f"{k}: {v}")


    shape = analyze_shape(phase, flux)

    print("\n===== Shape Analysis =====")
    for k, v in shape.items():
        print(f"{k}: {v}")

    label, confidence = classify_candidate(features, shape)

    print("\n===== Classification =====")
    print(f"Prediction : {label}")
    print(f"Confidence : {confidence}%")


    confidence, reasons = validate_candidate(features, shape)

    print("\n===== Validation =====")
    print(f"Scientific Confidence : {confidence}%")

    print("\nReasons:")

    for reason in reasons:
        print(f"- {reason}")


    # Add additional information before saving
    features["Target"] = target_name
    features["TIC_ID"] = tic_id
    features["Sector"] = sector
    features["Mission"] = MISSION
    features["Expected_Class"] = expected_class
    features["Published_Period"] = published_period
    features["Period_Error(%)"]=round(abs((features["period"] - published_period) / published_period) * 100, 4)
    features["Prediction"] = label
    features["Confidence"] = confidence
    


    column_order = [
        "Target",
        "TIC_ID",
        "Sector",
        "Mission",
        "Expected_Class",

        "Published_Period",
        "period",
        "Period_Error(%)",
        "duration",
        "depth",
        "snr",

        "mean_flux",
        "std_flux",
        "num_points",

        "Prediction",
        "Confidence"
    ]

    df = pd.DataFrame([features])
    df = df[column_order]  # Reorder columns

    features_file = "output/results/features.csv"
    if os.path.exists(features_file):
        df.to_csv(
            features_file,
            mode="a",
            header=False,
            index=False
        )
    else:
        df.to_csv(
            features_file,
            index=False
        )


    print("\nFeatures saved successfully.")

    generate_report(
        target_name=target_name,
        features=features,
        shape=shape,
        prediction=label,
        confidence=confidence,
        reasons=reasons
    )
    save_validation_result(
        target_name=target_name,
        tic_id=tic_id,
        expected_class=expected_class,
        predicted_class=label,
        published_period=published_period,
        detected_period=features["period"],
        features=features,
        confidence=confidence
    )

if __name__ == "__main__":
    run_pipeline(TARGET_NAME, TIC_ID, SECTOR, EXPECTED_CLASS, PUBLISHED_PERIOD)