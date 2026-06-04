# 🛡️ Fraud Insight Logic

Welcome to **Fraud Insight Logic**, a modular Python repository showcasing an end-to-end Machine Learning pipeline for automated fraud detection. Every task is designed with professional structure and educational clarity — perfect for portfolio demonstrations, interviews, or further extension.

---

## 🎯 Purpose

This repository captures the evolution of Natural Language Processing (NLP) knowledge applied to Compliance and Fraud Prevention. Instead of relying on manual review, this project demonstrates how to automatically analyze the text of transaction logs and classify them into specific risk categories in real-time.

You'll find tasks that demonstrate:
- Generating realistic, imbalanced financial data
- Structured data handling and cleaning with `pandas`
- Text vectorization strategy using `TF-IDF` with bigrams
- Training and validating a `LinearSVC` classification model
- Interactive CLI deployment for real-time risk assessment

---

## 🧩 Modules Included

All scripts are located directly in the root folder of the project. Each `.py` file represents a step for this educational task:

| 📁 File | 🔎 Description |
|--------|----------------|
| `generate_dataset.py` | Generates a simulated dataset of 2,500 highly imbalanced transaction logs |
| `train_fraud_model.py` | Cleans data, applies vectorization, trains the model, and serializes the assets |
| `predict_risk.py` | Interactive CLI that loads the saved model for manual testing of new transactions |

*(Note: Running the generation and training scripts will auto-generate `transaction_logs.csv` and a `models/` folder containing the `.joblib` files.)*

---

## ▶️ How to Run

1. Clone or download this repository
2. Ensure Python 3 is installed along with the required libraries (`pandas`, `scikit-learn`, `joblib`)
3. Generate the data and train the model via terminal:
   `python generate_dataset.py`
   `python train_fraud_model.py`
4. Launch the interactive testing CLI:
   `python predict_risk.py`
5. Observe the real-time risk assessment by pasting transaction descriptions (e.g., "Login from new device in Russia").

---

## 💡 Concepts & Technologies Used

- Python 3 with `pandas` for data manipulation
- `scikit-learn` for Machine Learning pipelines
- Natural Language Processing: `TfidfVectorizer` with `ngram_range=(1, 2)`
- Classification algorithm: `LinearSVC` (Support Vector Classification)
- Model serialization and deployment using `joblib`
- Formatted terminal output and interactive user input loops
- Modular architecture with clean file organization

---

## 👤 Author

**Name**: Marian-Daniel Bodea  
**Email**: bodea7744@gmail.com  
**GitHub**: [github.com/Bodea7744](https://github.com/Bodea7744)  
**LinkedIn**: [linkedin.com/in/marian-daniel-bodea](https://linkedin.com/in/marian-daniel-bodea)

---

## 📜 License

This repository is protected under the  
[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/)  

> Shared strictly for educational showcasing and portfolio presentation. Commercial reuse or modification is prohibited without prior written consent.