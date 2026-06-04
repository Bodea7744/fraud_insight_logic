import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_and_save_fraud_model():
    print("⏳ Loading the transaction logs dataset...")
    try:
        # Load the generated dataset
        df = pd.read_csv('transaction_logs.csv')
    except FileNotFoundError:
        print("❌ Error: 'transaction_logs.csv' not found! Please run generate_dataset.py first.")
        return

    print("🧹 Cleaning and preprocessing data...")
    # Ensure column names are clean
    df.columns = df.columns.str.strip()
    
    # We only need the description and the target category
    df_clean = df[['Log_Description', 'Risk_Category']].copy().dropna()

    # Normalize the text (lowercase) for better NLP processing
    df_clean['Clean_Description'] = df_clean['Log_Description'].str.lower()

    # Define Features (X) and Target Labels (y)
    X = df_clean['Clean_Description']
    y = df_clean['Risk_Category']

    # Split the data into Training (80%) and Testing (20%) sets
    # stratify=y ensures the same proportion of fraud categories in both sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    print("⚙️ Vectorizing text using TF-IDF (extracting unigrams and bigrams)...")
    # Using ngram_range=(1, 2) helps capture specific phrases like "password reset" or "apple pay"
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=10000)
    
    # Fit the vectorizer on training data and transform both sets
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("🤖 Training the Linear SVC Classifier...")
    # LinearSVC is highly effective for text classification and heavily imbalanced datasets
    model = LinearSVC(random_state=42)
    model.fit(X_train_vec, y_train)

    # Validate the model
    y_pred = model.predict(X_test_vec)
    acc = accuracy_score(y_test, y_pred)
    print(f"\n📊 Model Accuracy on Test Data: {acc * 100:.2f}%")
    
    print("\n📈 Detailed Classification Report:")
    print(classification_report(y_test, y_pred))

    print("💾 Saving the trained model and vectorizer for production...")
    # Create the models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Serialize the objects using joblib
    joblib.dump(model, 'models/fraud_classifier_model.joblib')
    joblib.dump(vectorizer, 'models/tfidf_vectorizer.joblib')

    print("✅ Complete! The .joblib files have been successfully saved in the 'models' folder.")

if __name__ == "__main__":
    train_and_save_fraud_model()