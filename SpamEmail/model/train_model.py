import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score
import joblib
import os

def generate_data():
    """Generates a synthetic dataset for spam classification if external dataset is not available."""
    # Data: (text, label) -> label 1 for spam, 0 for ham
    data = [
        ("Congratulations! You've won a $1,000 Walmart gift card. Click here to claim.", 1),
        ("Free entry in 2 a weekly comp to win FA Cup final tkts 21st May 2005.", 1),
        ("URGENT! Your mobile number has been awarded a $2,000 prize. Call 09061701461 to claim.", 1),
        ("Get the latest hidden secrets to making money fast! No experience required.", 1),
        ("Exclusive offer: Buy 1 get 1 free on all designer watches.", 1),
        ("WINNER! You have been selected for a cash prize. Reply to this message to claim.", 1),
        ("Account Alert: Your bank account has been locked. Verify your identity at this link.", 1),
        ("Hey, how are you doing today?", 0),
        ("Are we still meeting for lunch at 1 PM?", 0),
        ("Can you please send me the report by end of the day?", 0),
        ("The weather is really nice today. Let's go for a walk.", 0),
        ("I'll be a bit late for the meeting, sorry.", 0),
        ("Just checking in to see if you received my previous email.", 0),
        ("Don't forget to buy milk on your way home.", 0),
        ("I'm looking forward to our trip next weekend!", 0),
        ("Did you see the latest episode of that show?", 0),
        ("Your Amazon order has been shipped and will arrive tomorrow.", 0),
        ("Reminder: Appointment with Dr. Smith tomorrow at 10 AM.", 0),
        ("Thanks for the help yesterday, I really appreciate it.", 0),
        ("Let me know if you need anything else from my side.", 0),
        # Adding more data to ensure models can actually learn something
        ("Claim your free prize now! Special offer ends tonight.", 1),
        ("Verify your account immediately or it will be suspended.", 1),
        ("Double your income with this simple trick. Sign up now.", 1),
        ("Limited time offer: Huge discounts on luxury cars.", 1),
        ("You have won a lottery! Click to receive your money.", 1),
        ("Meeting scheduled for tomorrow at the main conference room.", 0),
        ("Could you please review the attached document?", 0),
        ("Happy Birthday! Hope you have a great day.", 0),
        ("Please find the meeting minutes attached.", 0),
        ("I'll call you back in 5 minutes.", 0)
    ]
    
    # Expand dataset to make it a bit more robust (duplicating with slight variations)
    expanded_data = data * 5
    df = pd.DataFrame(expanded_data, columns=['text', 'label'])
    return df

def train():
    print("Step 1: Loading/Generating Data...")
    df = generate_data()
    
    X = df['text']
    y = df['label']
    
    # Step 2: TF-IDF Vectorization
    print("Step 2: Vectorizing Text...")
    vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
    X_vectorized = vectorizer.fit_transform(X)
    
    # Step 3: Split Data
    X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.2, random_state=42)
    
    # Step 4: Train & Compare Models
    print("Step 3: Training Models...")
    
    # Model 1: Multinomial Naive Bayes
    nb_model = MultinomialNB()
    nb_model.fit(X_train, y_train)
    nb_preds = nb_model.predict(X_test)
    nb_acc = accuracy_score(y_test, nb_preds)
    
    # Model 2: Linear SVC (Support Vector Machine)
    svc_model = LinearSVC(dual=False)
    svc_model.fit(X_train, y_train)
    svc_preds = svc_model.predict(X_test)
    svc_acc = accuracy_score(y_test, svc_preds)
    
    print(f"--- Model Results ---")
    print(f"Naive Bayes Accuracy: {nb_acc * 100:.2f}%")
    print(f"Linear SVC Accuracy: {svc_acc * 100:.2f}%")
    
    # Select Best Model
    if svc_acc >= nb_acc:
        best_model = svc_model
        model_name = "LinearSVC"
        print(f"Best Model: Linear SVC")
    else:
        best_model = nb_model
        model_name = "Naive Bayes"
        print(f"Best Model: Naive Bayes")
    
    # Save best model and vectorizer
    print("Step 4: Saving Best Model and Vectorizer...")
    os.makedirs('model', exist_ok=True)
    joblib.dump(best_model, 'model/spam_model.pkl')
    joblib.dump(vectorizer, 'model/vectorizer.pkl')
    
    # Save model info for app.py to display accuracy
    with open('model/model_info.txt', 'w') as f:
        f.write(f"Model: {model_name}\nAccuracy: {max(nb_acc, svc_acc) * 100:.2f}%")
        
    print("Training Complete!")

if __name__ == "__main__":
    train()
