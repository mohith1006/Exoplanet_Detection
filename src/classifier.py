def classify_candidate(features, shape):

    score = 0

    # Period
    if 0.5 <= features["period"] <= 20:
        score += 20

    # Transit depth
    if 0.0005 <= features["depth"] <= 0.03:
        score += 25

    # Signal-to-noise ratio
    if features["snr"] > 0.05:
        score += 20

    # Symmetry
    if shape["symmetry"] < 0.001:
        score += 20

    # Transit width
    if 0.002 <= shape["width"] <= 0.05:
        score += 15

    if shape["shape"] == "U-shaped":
        score += 15
    elif shape["shape"] == "Intermediate":
        score += 8
    else:
        score += 0  

    confidence = score

    if confidence >= 80:
        label = "Likely Exoplanet Candidate"

    elif confidence >= 50:
        label = "Possible Transit Candidate"

    else:
        label = "Likely Noise / False Positive"

    return label, confidence