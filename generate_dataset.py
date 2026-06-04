import pandas as pd
import random
from datetime import datetime, timedelta

def generate_fraud_logs(num_records=2500):
    print(f"⏳ Generating {num_records} records for transaction_logs.csv...")
    
    # Target Labels (Risk Categories)
    categories = ['Legitimate', 'Card Testing Fraud', 'Account Takeover', 'Phishing Attempt']
    
    # Text Templates (Input Features) for NLP
    templates = {
        'Legitimate': [
            "Standard POS transaction at {merchant} in {city}",
            "Monthly subscription renewal for {service}",
            "Successful login and standard transfer of {amount} to saved payee",
            "In-store payment via Apple Pay at {merchant}",
            "Online purchase at {merchant} with 3D Secure verification successful"
        ],
        'Card Testing Fraud': [
            "Multiple declined low-value attempts ({amount}) at {merchant} without CVV",
            "High velocity micro-transactions ending in .00 or .99 at {merchant}",
            "Successive zip code failures for small charges at {merchant}",
            "Rapid sequence of 1$ authorizations followed by a high value attempt",
            "Repeated authorization requests from same IP but different card numbers"
        ],
        'Account Takeover': [
            "Login from new device in {country} followed by immediate password reset",
            "Multiple failed logins from {country} followed by success and immediate wire transfer",
            "Primary email changed and 2FA disabled from unverified IP",
            "Simultaneous active sessions from geographically impossible locations ({city} and {country})",
            "User device profile changed entirely before a high-value withdrawal of {amount}"
        ],
        'Phishing Attempt': [
            "User reported receiving SMS alert with fake login link leading to credential harvest",
            "Suspicious email mimicking {service} support containing malicious attachment",
            "Customer clicked unrecognized link prompting for OTP code",
            "Alert: domain mismatch on login portal origin",
            "User account compromised via social engineering call pretending to be IT support"
        ]
    }

    # Variables to make data look realistic
    merchants = ['Amazon', 'Netflix', 'Uber', 'Local Grocery', 'Gas Station', 'Steam', 'Apple Store']
    services = ['Netflix', 'Spotify', 'AWS', 'Adobe', 'Microsoft 365']
    cities = ['Bucharest', 'London', 'New York', 'Berlin', 'Paris', 'Dubai']
    countries = ['Russia', 'Nigeria', 'China', 'Brazil', 'Vietnam', 'Unknown']
    
    data = []
    start_date = datetime(2025, 1, 1)

    for i in range(num_records):
        # Imbalanced distribution (simulating real-world scenarios: mostly legitimate)
        category = random.choices(categories, weights=[0.60, 0.15, 0.15, 0.10], k=1)[0]
        
        template = random.choice(templates[category])
        
        # Generate the description by injecting variables
        description = template.format(
            merchant=random.choice(merchants),
            service=random.choice(services),
            city=random.choice(cities),
            country=random.choice(countries),
            amount=f"${random.randint(1, 999)}.{random.choice(['00', '50', '99'])}"
        )
        
        # Generate Log ID and Timestamp
        log_id = f"LOG-{10000 + i}"
        timestamp = start_date + timedelta(minutes=random.randint(1, 500000))
        
        data.append([log_id, timestamp.strftime("%Y-%m-%d %H:%M:%S"), description.lower(), category])

    # Create DataFrame and save to CSV
    df = pd.DataFrame(data, columns=['Log_ID', 'Timestamp', 'Log_Description', 'Risk_Category'])
    
    # Shuffle the dataset
    df = df.sample(frac=1).reset_index(drop=True)
    
    df.to_csv('transaction_logs.csv', index=False)
    print("✅ File 'transaction_logs.csv' generated successfully!")

if __name__ == "__main__":
    generate_fraud_logs()