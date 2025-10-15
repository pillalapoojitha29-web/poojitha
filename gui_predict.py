# src/gui_predict.py
import sys
import os
import numpy as np
import joblib
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QFileDialog, QMessageBox
)
from extract_features import extract_features_for_model

class MalwarePredictorGUI(QWidget):
    def __init__(self):
        super().__init__()

        # Window setup
        self.setWindowTitle("🔒 Android Malware Detection")
        self.setGeometry(600, 400, 650, 450)

        layout = QVBoxLayout()

        # Label
        self.apk_label = QLabel("📱 No APK selected")
        layout.addWidget(self.apk_label)

        # Buttons
        self.select_btn = QPushButton("📂 Select APK File")
        self.select_btn.clicked.connect(self.select_apk)
        layout.addWidget(self.select_btn)

        self.predict_btn = QPushButton("🚀 Predict Malware")
        self.predict_btn.clicked.connect(self.predict_apk)
        layout.addWidget(self.predict_btn)

        # Set layout
        self.setLayout(layout)

        # Variables
        self.selected_apk = None
        self.model = None

        # Load model
        self.load_model()

    def load_model(self):
        try:
            model_path = os.path.join(os.path.dirname(__file__), "../models/rf_model.joblib")
            if not os.path.exists(model_path):
                QMessageBox.critical(self, "Error", f"Model not found:\n{model_path}")
                return
            self.model = joblib.load(model_path)
            print("✅ Model loaded successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load model:\n{e}")

    def select_apk(self):
        apk_path, _ = QFileDialog.getOpenFileName(self, "Select APK", "", "APK Files (*.apk)")
        if apk_path:
            self.selected_apk = apk_path
            self.apk_label.setText(f"📦 Selected: {os.path.basename(apk_path)}")

    def predict_apk(self):
        if not self.selected_apk:
            QMessageBox.warning(self, "Warning", "Please select an APK first!")
            return
        if not self.model:
            QMessageBox.critical(self, "Error", "Model not loaded!")
            return

        try:
            QMessageBox.information(self, "Processing", "Extracting features... Please wait.")
            features = extract_features_for_model(self.selected_apk)

            if features is None:
                raise ValueError("Feature extraction returned None")

            features = np.array(features).reshape(1, -1)
            prediction = self.model.predict(features)[0]
            label = "🛑 HARMFUL" if prediction == 1 else "✅ NOT HARMFUL"

            QMessageBox.information(self, "Prediction Result", f"Prediction: {label}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Prediction failed:\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MalwarePredictorGUI()
    window.show()
    sys.exit(app.exec_())