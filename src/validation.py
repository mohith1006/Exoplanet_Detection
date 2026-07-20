from numpy import shape
import pandas as pd
import os

def validate_candidate(features, shape):

    score = 0
    reasons = []

    # ---------- SNR ----------
    if features["snr"] >= 0.06:
        score += 30
        reasons.append("Strong transit signal (high SNR)")
    elif features["snr"] >= 0.04:
        score += 20
        reasons.append("Moderate transit signal")
    else:
        score += 10
        reasons.append("Weak transit signal")

    # ---------- Transit Depth ----------
    if 0.001 <= features["depth"] <= 0.03:
        score += 25
        reasons.append("Transit depth within expected planetary range")
    else:
        reasons.append("Transit depth outside common planetary range")

    # ---------- Symmetry ----------
    if shape["symmetry"] < 0.0001:
        score += 25
        reasons.append("Highly symmetric transit")
    elif shape["symmetry"] < 0.001:
        score += 15
        reasons.append("Moderately symmetric transit")
    else:
        reasons.append("Asymmetric transit")

    # ---------- Transit Width ----------
    if 0.002 <= shape["width"] <= 0.05:
        score += 20
        reasons.append("Transit width is consistent with a planetary transit")
    else:
        reasons.append("Transit width appears unusual")

    confidence = min(score, 100)

    return confidence, reasons




def save_validation_result(
    target_name,
    tic_id,
    expected_class,
    predicted_class,
    published_period,
    detected_period,
    features,
    confidence
):
    """
    Save one validation result to validation_results.csv
    """

    os.makedirs("output/results", exist_ok=True)

    filename = "output/results/validation_results.csv"

    # Calculate percentage error
    if published_period is not None:
        period_error = abs(detected_period - published_period) / published_period * 100
    else:
        period_error = None

    # PASS / FAIL
    if expected_class == "Confirmed Planet":
        status = (
            "PASS"
            if predicted_class == "Likely Exoplanet Candidate"
            else "FAIL"
        )
    else:
        status = (
            "PASS"
            if predicted_class != "Likely Exoplanet Candidate"
            else "FAIL"
        )

    row = {
        "TIC_ID": tic_id,
        "Target_Name": target_name,
        "Expected_Class": expected_class,
        "Predicted_Class": predicted_class,
        "Published_Period": published_period,
        "Detected_Period": detected_period,
        "Period_Error(%)": period_error,
        "Depth": features["depth"],
        "Duration": features["duration"],
        "SNR": features["snr"],
        "Confidence": confidence,
        "Status": status,
    }

    df = pd.DataFrame([row])

    if os.path.exists(filename):
        df.to_csv(filename, mode="a", header=False, index=False)
    else:
        df.to_csv(filename, index=False)

    print("Validation result saved successfully.")