from validation_targets import VALIDATION_TARGETS
from main import run_pipeline

print("=" * 60)
print("RUNNING VALIDATION DATASET")
print("=" * 60)

for target in VALIDATION_TARGETS:

    print("\n------------------------------------")
    print(f"Running: {target['name']}")
    print("------------------------------------")

    run_pipeline(
        target_name=target["name"],
        tic_id=target["tic"],
        sector=target["sector"],
        expected_class=target["expected"],
        published_period=target["published_period"]
    )

print("\n")
print("=" * 60)
print("ALL VALIDATION TARGETS COMPLETED")
print("=" * 60)