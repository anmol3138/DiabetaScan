
import joblib

# Load final model package
final_model = joblib.load("models/diabetascan_final.pkl")

print("========== MODEL VERIFICATION ==========")

print("Package loaded successfully!")
print("Model Type:", type(final_model["model"]).__name__)
print("Threshold:", final_model["threshold"])
print("Number of Features:", len(final_model["features"]))

print("\nFeature Names:")
for feature in final_model["features"]:
    print("-", feature)

print("\nModel verification completed successfully!")
