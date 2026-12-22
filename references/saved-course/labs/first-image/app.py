import platform
import socket

def predict(score):
    if score >= 0.7:
        return "High Confidence"
    return "Low Confidence"

score = 0.85
print("ML Prediction Application")
print("Application Version: 1.0")
print("Python Version:", platform.python_version())
print("Operating System:", platform.system())
print("Hostname:", socket.gethostname())
print("Prediction Score:", score)
print("Prediction Result:", predict(score))
