# 🛡️ Sentinel AI: Real-Time Phishing Detection System

[![Accuracy](https://img.shields.io/badge/Accuracy-97.80%25-green.svg)](#)
[![F1-Score](https://img.shields.io/badge/F1--Score-0.97-blue.svg)](#)
[![ML-Model](https://img.shields.io/badge/Model-Linear%20SVM-orange.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Sentinel AI is a high-performance cybersecurity solution that bridges the gap between complex machine learning and user-centric security. It uses a **Support Vector Machine (SVM)** to analyze email content and **Explainable AI (LIME)** to visually show users exactly why an email is flagged as suspicious.

## 🚀 Key Features
* **97.80% Accuracy:** Advanced text classification using optimized Linear SVM.
* **Explainable AI (XAI):** Real-time reasoning using LIME (Local Interpretable Model-agnostic Explanations).
* **Instant Analysis:** Sub-1-second inference time for immediate results.
* **Modern Dashboard:** Sleek, responsive "Cyberpunk" UI built for security professionals.
* **Dual-Scanning:** Supports single-email input and bulk batch processing.

## 🛠️ Tech Stack
| Layer | Technology |
| :--- | :--- |
| **Backend** | Python 3.x, Flask, Scikit-Learn |
| **Frontend** | React.js, TypeScript, Tailwind CSS, Framer Motion |
| **Explainability** | LIME (Interpretable Model Highlighting) |
| **Deployment** | Flask-CORS (Cross-Origin Resource Sharing) |

## 📊 Performance Metrics
Based on testing across 2,000 email samples:
- **Overall Accuracy:** 97.80%
- **Phishing Recall:** 0.98 (Detects 98% of actual phishing attempts)
- **False Positive Rate:** ~2.1%
- **Processing Time:** < 100ms per email

## ⚙️ Installation & Setup

### 1. Backend (The Brain)
```bash
# Install dependencies
pip install flask flask-cors pandas scikit-learn lime

# Start the Flask server
python app.py
