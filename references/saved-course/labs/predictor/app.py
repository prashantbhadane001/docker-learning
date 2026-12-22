import numpy as np

score = np.mean([0.85, 0.92, 0.78, 0.95])
threshold = 0.80
print(round(score, 3), "high" if score >= threshold else "low")
