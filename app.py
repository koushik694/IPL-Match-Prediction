"""
IPL Prediction – Flask REST API
Serves predictions from the trained ML models.
Endpoints:
  POST /predict          – predict winner
  GET  /models/accuracy  – return model accuracy comparison
  GET  /metadata         – teams, venues etc.
  GET  /health           – health-check
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle, json, os
import numpy as np

app = Flask(__name__)
CORS(app)

# ─── Load Artifacts ──────────────────────────────────────────────────────────
BASE = os.path.dirname(__file__)

def _load(filename):
    with open(os.path.join(BASE, 'model', filename), 'rb') as f:
        return pickle.load(f)

def _load_json(filename):
    with open(os.path.join(BASE, 'model', filename)) as f:
        return json.load(f)

try:
    LR_MODEL  = _load('logistic_regression.pkl')
    RF_MODEL  = _load('random_forest.pkl')
    ENCODERS  = _load('encoders.pkl')
    METADATA  = _load_json('metadata.json')
    print("✅ Models and encoders loaded successfully")
except FileNotFoundError as e:
    print(f"⚠️  Could not load models: {e}")
    print("   Run  python model/train_model.py  first.")
    LR_MODEL = RF_MODEL = ENCODERS = METADATA = None

# ─── Helpers ─────────────────────────────────────────────────────────────────
def safe_transform(encoder, value: str):
    """Transform a value; if unseen, fall back to 0."""
    classes = list(encoder.classes_)
    if value in classes:
        return encoder.transform([value])[0]
    return 0   # unknown category → index 0

def build_features(data: dict) -> np.ndarray:
    team1         = data['team1']
    team2         = data['team2']
    venue         = data['venue']
    toss_winner   = data['tossWinner']
    toss_decision = data.get('tossDecision', 'bat')

    team1_enc     = safe_transform(ENCODERS['team1'], team1)
    team2_enc     = safe_transform(ENCODERS['team2'], team2)
    venue_enc     = safe_transform(ENCODERS['venue'], venue)
    toss_team1    = 1 if toss_winner == team1 else 0
    toss_dec_enc  = 1 if toss_decision.lower() == 'bat' else 0

    return np.array([[team1_enc, team2_enc, venue_enc, toss_team1, toss_dec_enc]])

def make_prediction(model, features, team1, team2):
    prob    = model.predict_proba(features)[0]   # [p_team2, p_team1]
    pred    = model.predict(features)[0]
    winner  = team1 if pred == 1 else team2
    win_prob = float(prob[1]) if pred == 1 else float(prob[0])
    return winner, round(win_prob * 100, 2)

# ─── Routes ──────────────────────────────────────────────────────────────────
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'UP', 'models_loaded': LR_MODEL is not None})


@app.route('/metadata', methods=['GET'])
def metadata():
    if not METADATA:
        return jsonify({'error': 'Models not loaded'}), 503
    return jsonify(METADATA)


@app.route('/models/accuracy', methods=['GET'])
def model_accuracy():
    if not METADATA:
        return jsonify({'error': 'Models not loaded'}), 503
    return jsonify({
        'accuracies': METADATA['model_accuracies'],
        'best_model': max(METADATA['model_accuracies'],
                          key=METADATA['model_accuracies'].get)
    })


@app.route('/predict', methods=['POST'])
def predict():
    if not LR_MODEL:
        return jsonify({'error': 'Models not loaded. Run train_model.py first.'}), 503

    data = request.get_json(force=True)
    required = ['team1', 'team2', 'venue', 'tossWinner']
    missing  = [k for k in required if k not in data]
    if missing:
        return jsonify({'error': f'Missing fields: {missing}'}), 400

    try:
        features = build_features(data)

        lr_winner, lr_prob = make_prediction(LR_MODEL, features, data['team1'], data['team2'])
        rf_winner, rf_prob = make_prediction(RF_MODEL, features, data['team1'], data['team2'])

        # Weighted ensemble (RF gets slightly more weight)
        rf_acc = METADATA['model_accuracies'].get('random_forest', 0.5)
        lr_acc = METADATA['model_accuracies'].get('logistic_regression', 0.5)
        total  = rf_acc + lr_acc

        team1_prob = ((rf_prob if rf_winner == data['team1'] else 100 - rf_prob) * rf_acc +
                      (lr_prob if lr_winner == data['team1'] else 100 - lr_prob) * lr_acc) / total
        ensemble_winner = data['team1'] if team1_prob >= 50 else data['team2']
        ensemble_prob   = round(team1_prob if ensemble_winner == data['team1'] else 100 - team1_prob, 2)

        return jsonify({
            'team1': data['team1'],
            'team2': data['team2'],
            'venue': data['venue'],
            'tossWinner': data['tossWinner'],
            'tossDecision': data.get('tossDecision', 'bat'),
            'predictions': {
                'logistic_regression': {
                    'winner': lr_winner,
                    'confidence': lr_prob,
                    'accuracy': METADATA['model_accuracies'].get('logistic_regression')
                },
                'random_forest': {
                    'winner': rf_winner,
                    'confidence': rf_prob,
                    'accuracy': METADATA['model_accuracies'].get('random_forest')
                },
                'ensemble': {
                    'winner': ensemble_winner,
                    'confidence': ensemble_prob
                }
            }
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─── Entry ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)
