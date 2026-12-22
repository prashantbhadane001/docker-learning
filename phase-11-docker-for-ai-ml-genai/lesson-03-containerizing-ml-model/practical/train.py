from pathlib import Path
import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# Load dataset
X, y = load_iris(return_X_y=True)
# Create model
model = LogisticRegression(max_iter=500)
# Train model
model.fit(X, y)
# Create model directory
Path("/app/models").mkdir(exist_ok=True)
# Save model
joblib.dump(model, "/app/models/model.joblib")
print("Model trained successfully")
