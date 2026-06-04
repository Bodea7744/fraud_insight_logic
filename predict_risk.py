import joblib
import os
import warnings

# Suppress scikit-learn warnings about feature names to keep the console clean
warnings.filterwarnings("ignore", category=UserWarning)

def load_fraud_components():
    """Loads the trained model and vectorizer from disk."""
    model_path = 'models/fraud_classifier_model.joblib'
    vectorizer_path = 'models/tfidf_vectorizer.joblib'
    
    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        print("❌ Error: Model files not found!")
        print("💡 Please run 'train_fraud_model.py' first to generate them.")
        return None, None
        
    # Load using joblib
    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
        
    return model, vectorizer

def main():
    print("="*60)
    print("🛡️  Automated Fraud Risk Classifier (NLP)")
    print("="*60)
    
    print("⏳ Loading the Machine Learning model (Linear SVC)...")
    model, vectorizer = load_fraud_components()
    
    if model is None or vectorizer is None:
        return
        
    print("✅ Model loaded successfully!\n")
    print("💡 Enter a transaction log or alert description to assess risk.")
    print("🚪 Type 'exit' or 'quit' to close the application.\n")
    
    while True:
        user_input = input("Transaction Log: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Session closed. Stay secure!")
            break
            
        if not user_input.strip():
            print("⚠️ Please enter a valid log description.")
            continue
            
        # Clean the input to match training data
        clean_input = user_input.lower()
        
        # Transform the text using the learned vocabulary
        input_vec = vectorizer.transform([clean_input])
        
        # Make the prediction
        prediction = model.predict(input_vec)[0]
        
        # Add some visual flair based on the prediction
        if prediction == "Legitimate":
            print(f"🟢 Risk Assessment: ---> [ {prediction} ] <--- \n")
        else:
            print(f"🔴 ALERT: ---> [ {prediction} ] detected! <--- \n")

if __name__ == "__main__":
    main()