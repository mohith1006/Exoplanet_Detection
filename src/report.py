from datetime import datetime
import os

def generate_report(target_name, features, shape, prediction, confidence, reasons):

    os.makedirs("output/results", exist_ok=True)

    safe_name = target_name.replace(" ", "_")
    filename = f"output/results/{safe_name}_analysis_report.txt"

    with open(filename, "w") as f:

        f.write("="*60 + "\n")
        f.write("       EXOPLANET CANDIDATE ANALYSIS REPORT\n")
        f.write("="*60 + "\n\n")

        f.write(f"Generated : {datetime.now()}\n\n")

        f.write("TRANSIT PARAMETERS\n")
        f.write("-"*30 + "\n")
        f.write(f"Target          : {target_name}\n")
        f.write(f"Period          : {features['period']:.4f} days\n")
        f.write(f"Duration        : {features['duration']:.4f} days\n")
        f.write(f"Depth           : {features['depth']:.6f}\n")
        f.write(f"SNR             : {features['snr']:.4f}\n")
        f.write(f"Mean Flux       : {features['mean_flux']:.6f}\n")
        f.write(f"Flux Std Dev    : {features['std_flux']:.6f}\n")
        f.write(f"Observations    : {features['num_points']}\n\n")

        f.write("TRANSIT SHAPE ANALYSIS\n")
        f.write("-"*30 + "\n")
        f.write(f"Shape Depth     : {shape['depth']:.6f}\n")
        f.write(f"Transit Width   : {shape['width']:.6f}\n")
        f.write(f"Symmetry        : {shape['symmetry']:.8f}\n\n")

        f.write("CLASSIFICATION\n")
        f.write("-"*30 + "\n")
        f.write(f"Prediction      : {prediction}\n")
        f.write(f"Confidence      : {confidence}%\n\n")

        f.write("VALIDATION REASONS\n")
        f.write("-"*30 + "\n")

        for reason in reasons:
            f.write(f"• {reason}\n")

        f.write("\n")
        f.write("="*60 + "\n")
        f.write("End of Report\n")

    print("\nAnalysis report saved successfully!")