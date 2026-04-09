# 🏏 IPL Match Prediction System

A full-stack machine learning application that predicts IPL match outcomes using **Python (Flask + scikit-learn)** as the ML backend and **Java (Spring Boot)** as the application server, with a responsive HTML/JS dashboard.

---

## 📁 Project Structure

```
ipl-prediction/
├── ml-service/                     # Python ML Service
│   ├── model/
│   │   └── train_model.py          # Training script (LR + Random Forest)
│   ├── data/
│   │   └── matches.csv             # IPL dataset (add your own or generate)
│   ├── app.py                      # Flask REST API
│   ├── generate_sample_data.py     # Generates synthetic data for testing
│   ├── requirements.txt
│   └── Dockerfile
│
├── backend/                        # Spring Boot Application
│   ├── src/main/java/com/ipl/prediction/
│   │   ├── IplPredictionApplication.java
│   │   ├── controller/
│   │   │   ├── PredictionController.java
│   │   │   ├── TeamController.java
│   │   │   └── MatchController.java
│   │   ├── service/
│   │   │   ├── MlClientService.java    # Calls Flask API
│   │   │   ├── TeamService.java
│   │   │   └── MatchService.java
│   │   ├── model/
│   │   │   ├── Team.java
│   │   │   └── Match.java
│   │   ├── repository/
│   │   │   ├── TeamRepository.java
│   │   │   └── MatchRepository.java
│   │   ├── dto/
│   │   │   ├── PredictionRequest.java
│   │   │   └── PredictionResponse.java
│   │   └── config/
│   │       └── GlobalExceptionHandler.java
│   ├── src/main/resources/
│   │   ├── application.properties
│   │   └── data.sql                # IPL team seed data
│   ├── pom.xml
│   └── Dockerfile
│
├── frontend/
│   └── index.html                  # Full UI dashboard (pure HTML/CSS/JS)
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## ⚙️ Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| ML Model  | Python 3.11, scikit-learn, Flask    |
| Backend   | Java 17, Spring Boot 3.2, JPA       |
| Database  | MySQL 8.3                           |
| Frontend  | HTML5, CSS3, Vanilla JavaScript     |
| Container | Docker, Docker Compose              |

---

## 🚀 Quick Start — Local Setup

### Prerequisites
- Java 17+
- Maven 3.9+
- Python 3.9+
- MySQL 8+
- Node.js (optional, for serving frontend)

---

### Step 1 — MySQL Database

```bash
mysql -u root -p
CREATE DATABASE ipl_prediction;
exit;
```

---

### Step 2 — ML Service (Python)

```bash
cd ml-service

# Create virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Option A: Generate synthetic data (quick start)
python generate_sample_data.py

# Option B: Use real Kaggle IPL dataset
# Download from: https://www.kaggle.com/datasets/ramjidoolla/ipl-data-set
# Place matches.csv inside ml-service/data/

# Train models (creates .pkl files)
python model/train_model.py

# Start Flask API on port 5001
python app.py
```

Expected output:
```
📂 Loading dataset...
🔧 Preprocessing...
🏋️  Training on 480 samples...
📊 Logistic Regression  Accuracy: 0.5833
🌲 Random Forest        Accuracy: 0.6167
🏆 Best model: random_forest
💾 Saving artifacts...
✅ Training complete!
 * Running on http://0.0.0.0:5001
```

---

### Step 3 — Spring Boot Backend

```bash
cd backend

# Update DB credentials in src/main/resources/application.properties if needed
# spring.datasource.username=root
# spring.datasource.password=root

# Build and run
mvn spring-boot:run
```

Spring Boot starts on **http://localhost:8080**

---

### Step 4 — Frontend

Simply open the file in your browser:

```bash
open frontend/index.html
# or on Windows: start frontend/index.html
```

Or serve it with Python's built-in server:

```bash
cd frontend
python -m http.server 3000
# Open http://localhost:3000
```

---

## 🐳 Docker Setup (Recommended)

Run everything with one command:

```bash
# From project root
docker-compose up --build
```

Services started:
| Service    | URL                        |
|------------|----------------------------|
| MySQL      | localhost:3306             |
| ML Flask   | http://localhost:5001      |
| Spring Boot| http://localhost:8080      |

Open `frontend/index.html` in your browser.

To stop:
```bash
docker-compose down
```

---

## 📡 REST API Reference

### ML Flask Service (port 5001)

| Method | Endpoint            | Description                   |
|--------|---------------------|-------------------------------|
| GET    | `/health`           | Health check                  |
| GET    | `/metadata`         | Teams, venues list            |
| GET    | `/models/accuracy`  | Model accuracy comparison     |
| POST   | `/predict`          | Get match prediction          |

**POST /predict — Request Body:**
```json
{
  "team1": "Mumbai Indians",
  "team2": "Chennai Super Kings",
  "venue": "Wankhede Stadium, Mumbai",
  "tossWinner": "Mumbai Indians",
  "tossDecision": "bat"
}
```

**Response:**
```json
{
  "team1": "Mumbai Indians",
  "team2": "Chennai Super Kings",
  "venue": "Wankhede Stadium, Mumbai",
  "tossWinner": "Mumbai Indians",
  "tossDecision": "bat",
  "predictions": {
    "logistic_regression": { "winner": "Mumbai Indians", "confidence": 58.3, "accuracy": 0.5833 },
    "random_forest":       { "winner": "Mumbai Indians", "confidence": 63.7, "accuracy": 0.6167 },
    "ensemble":            { "winner": "Mumbai Indians", "confidence": 61.8 }
  }
}
```

### Spring Boot Backend (port 8080)

| Method | Endpoint                  | Description                  |
|--------|---------------------------|------------------------------|
| POST   | `/api/predict`            | Predict & save to DB         |
| GET    | `/api/predict/accuracy`   | Model accuracies             |
| GET    | `/api/predict/metadata`   | Teams & venues               |
| GET    | `/api/predict/health`     | Service health               |
| GET    | `/api/teams`              | All teams                    |
| POST   | `/api/teams`              | Create team                  |
| GET    | `/api/matches`            | All stored matches           |
| DELETE | `/api/matches/{id}`       | Delete a match               |

---

## 🤖 Machine Learning Details

### Features Used
| Feature               | Type        | Encoding        |
|-----------------------|-------------|-----------------|
| Team 1                | Categorical | LabelEncoder    |
| Team 2                | Categorical | LabelEncoder    |
| Venue                 | Categorical | LabelEncoder    |
| Toss winner is Team 1 | Binary      | 0 / 1           |
| Toss decision         | Binary      | bat=1, field=0  |

### Target
`1` → Team 1 wins, `0` → Team 2 wins

### Models
- **Logistic Regression** — `max_iter=1000`, 80/20 train-test split
- **Random Forest** — `n_estimators=200`, `max_depth=10`, `random_state=42`
- **Ensemble** — Weighted average of both models by their individual accuracy

### Model Files Generated
```
ml-service/model/
├── logistic_regression.pkl
├── random_forest.pkl
├── encoders.pkl
└── metadata.json
```

---

## 🔭 Future Improvements

1. **Player-level features** — Include batting average, bowling economy, recent form
2. **Head-to-head records** — Win/loss ratio between specific teams
3. **Weather & pitch data** — Factor in conditions (day/night, pitch type)
4. **Deep learning** — LSTM for sequence-based form prediction
5. **Live data** — Integrate Cricbuzz / ESPN Cricinfo API for real-time lineup
6. **Authentication** — JWT-based user accounts to save personal prediction history
7. **Notifications** — Push alerts before a predicted match starts
8. **Model retraining** — Automated retraining pipeline with new season data

---

## 📂 GitHub Setup Guide

```bash
# 1. Initialize repo
git init
git add .
git commit -m "feat: initial IPL prediction system"

# 2. Create repo on GitHub (via UI or CLI)
gh repo create ipl-match-prediction --public

# 3. Push
git remote add origin https://github.com/<your-username>/ipl-match-prediction.git
git branch -M main
git push -u origin main
```

---

## 👨‍💻 Author

Built as a Final Year Computer Science Project.
Stack: Java 17 · Spring Boot 3 · Python 3.11 · scikit-learn · MySQL · Docker
