"""
IPL Match Prediction - Model Training Script
Trains Logistic Regression and Random Forest models on IPL historical data
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import json
import os
import warnings
warnings.filterwarnings('ignore')

# ─── Paths ───────────────────────────────────────────────────────────────────
DATA_PATH   = os.path.join(os.path.dirname(__file__), '..', 'data', 'matches.csv')
MODEL_DIR   = os.path.dirname(__file__)

# ─── 1. Load & Inspect ───────────────────────────────────────────────────────
def load_data():
    print("📂 Loading dataset...")
    df = pd.read_csv(DATA_PATH)
    print(f"   Shape: {df.shape}")
    print(f"   Columns: {list(df.columns)}")
    return df

# ─── 2. Preprocess ───────────────────────────────────────────────────────────
def preprocess(df: pd.DataFrame):
    print("\n🔧 Preprocessing...")

    # Keep only useful columns (works with both Kaggle IPL datasets)
    needed = ['team1', 'team2', 'venue', 'toss_winner', 'toss_decision', 'winner']
    df = df[needed].copy()

    # Drop rows with missing winner (abandoned matches)
    df.dropna(subset=['winner'], inplace=True)
    df.dropna(inplace=True)
    print(f"   Rows after cleaning: {len(df)}")

    # Derive toss-winner-is-team1 flag
    df['toss_winner_is_team1'] = (df['toss_winner'] == df['team1']).astype(int)

    # Encode toss_decision  (field=0, bat=1)
    df['toss_decision_enc'] = df['toss_decision'].map({'field': 0, 'bat': 1})
    df['toss_decision_enc'].fillna(0, inplace=True)

    # Target: 1 if team1 wins, 0 if team2 wins
    df['target'] = (df['winner'] == df['team1']).astype(int)

    # Label-encode categorical columns
    encoders = {}
    for col in ['team1', 'team2', 'venue']:
        le = LabelEncoder()
        df[col + '_enc'] = le.fit_transform(df[col].astype(str))
        encoders[col] = le

    feature_cols = ['team1_enc', 'team2_enc', 'venue_enc',
                    'toss_winner_is_team1', 'toss_decision_enc']
    X = df[feature_cols]
    y = df['target']

    print(f"   Features: {feature_cols}")
    print(f"   Class distribution:\n{y.value_counts()}")
    return X, y, encoders, feature_cols

# ─── 3. Train & Evaluate ─────────────────────────────────────────────────────
def train_and_evaluate(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n🏋️  Training on {len(X_train)} samples, testing on {len(X_test)}")

    results = {}

    # --- Logistic Regression ---
    print("\n📊 Logistic Regression")
    lr = LogisticRegression(max_iter=1000, random_state=42)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    lr_acc  = accuracy_score(y_test, lr_pred)
    print(f"   Accuracy: {lr_acc:.4f}")
    print(classification_report(y_test, lr_pred, target_names=['Team2 Wins','Team1 Wins']))
    results['logistic_regression'] = {
        'model': lr, 'accuracy': lr_acc,
        'report': classification_report(y_test, lr_pred, output_dict=True)
    }

    # --- Random Forest ---
    print("\n🌲 Random Forest")
    rf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_acc  = accuracy_score(y_test, rf_pred)
    print(f"   Accuracy: {rf_acc:.4f}")
    print(classification_report(y_test, rf_pred, target_names=['Team2 Wins','Team1 Wins']))
    results['random_forest'] = {
        'model': rf, 'accuracy': rf_acc,
        'report': classification_report(y_test, rf_pred, output_dict=True)
    }

    # Pick best
    best_name = max(results, key=lambda k: results[k]['accuracy'])
    print(f"\n🏆 Best model: {best_name} ({results[best_name]['accuracy']:.4f})")
    return results, best_name

# ─── 4. Save Artifacts ───────────────────────────────────────────────────────
def save_artifacts(results, encoders, feature_cols):
    print("\n💾 Saving artifacts...")

    for name, res in results.items():
        path = os.path.join(MODEL_DIR, f'{name}.pkl')
        with open(path, 'wb') as f:
            pickle.dump(res['model'], f)
        print(f"   Saved {path}")

    enc_path = os.path.join(MODEL_DIR, 'encoders.pkl')
    with open(enc_path, 'wb') as f:
        pickle.dump(encoders, f)
    print(f"   Saved {enc_path}")

    # Save metadata (accuracies + feature names) as JSON for the Flask API
    meta = {
        'feature_cols': feature_cols,
        'model_accuracies': {
            name: round(res['accuracy'], 4) for name, res in results.items()
        },
        'teams': list(encoders['team1'].classes_),
        'venues': list(encoders['venue'].classes_),
    }
    meta_path = os.path.join(MODEL_DIR, 'metadata.json')
    with open(meta_path, 'w') as f:
        json.dump(meta, f, indent=2)
    print(f"   Saved {meta_path}")

# ─── Main ────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    df              = load_data()
    X, y, enc, cols = preprocess(df)
    results, best   = train_and_evaluate(X, y)
    save_artifacts(results, enc, cols)
    print("\n✅ Training complete!")
