"""
generate_sample_data.py
Generates a realistic synthetic IPL matches CSV so you can train the model
without downloading the Kaggle dataset first.

Usage:  python generate_sample_data.py
Output: data/matches.csv  (600 rows)

Replace with the real Kaggle dataset for best results:
https://www.kaggle.com/datasets/ramjidoolla/ipl-data-set
"""

import pandas as pd
import numpy as np
import random, os

random.seed(42)
np.random.seed(42)

TEAMS = [
    'Mumbai Indians', 'Chennai Super Kings', 'Royal Challengers Bangalore',
    'Kolkata Knight Riders', 'Delhi Capitals', 'Sunrisers Hyderabad',
    'Rajasthan Royals', 'Punjab Kings', 'Lucknow Super Giants',
    'Gujarat Titans'
]

VENUES = [
    'Wankhede Stadium, Mumbai', 'MA Chidambaram Stadium, Chennai',
    'Eden Gardens, Kolkata', 'M.Chinnaswamy Stadium, Bangalore',
    'Arun Jaitley Stadium, Delhi', 'Rajiv Gandhi Intl Cricket Stadium, Hyderabad',
    'Sawai Mansingh Stadium, Jaipur', 'IS Bindra Stadium, Chandigarh',
    'Ekana Cricket Stadium, Lucknow', 'Narendra Modi Stadium, Ahmedabad'
]

TOSS_DECISIONS = ['bat', 'field']

rows = []
for _ in range(600):
    t1, t2 = random.sample(TEAMS, 2)
    venue   = random.choice(VENUES)
    toss_w  = random.choice([t1, t2])
    toss_d  = random.choice(TOSS_DECISIONS)

    # Bias winner slightly toward toss winner who chose to bat
    if toss_d == 'bat':
        winner = toss_w if random.random() < 0.55 else (t2 if toss_w == t1 else t1)
    else:
        winner = (t2 if toss_w == t1 else t1) if random.random() < 0.52 else toss_w

    rows.append({
        'team1': t1, 'team2': t2, 'venue': venue,
        'toss_winner': toss_w, 'toss_decision': toss_d, 'winner': winner
    })

out_dir = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, 'matches.csv')
pd.DataFrame(rows).to_csv(out_path, index=False)
print(f"✅ Generated {len(rows)} rows → {out_path}")
