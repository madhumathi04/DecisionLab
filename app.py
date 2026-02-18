import sqlite3
import pandas as pd
import random
from flask import Flask, render_template, jsonify, request
from analysis import analyze_data, get_category_distribution, get_outcome_trends, predict_outcome, get_scorecard
from ai_insights import get_ai_insights, ask_ai_question

app = Flask(__name__)
DB_NAME = "database.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS decisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            decision_type TEXT,
            option_chosen TEXT,
            risk_level TEXT,
            effort_level INTEGER,
            outcome_score INTEGER,
            category TEXT
        )
    ''')
    conn.commit()
    conn.close()

def seed_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM decisions')
    count = cur.fetchone()[0]
    
    if count < 100:
        print("Seeding database with 150+ records...")
        categories = ['Learning', 'Finance', 'Health', 'Productivity', 'Social', 'Career']
        risks = ['Low', 'Medium', 'High']
        
        decisions = []
        for _ in range(150):
            cat = random.choice(categories)
            risk = random.choice(risks)
            
            # Weighted logic for more realistic data patterns
            base_score = random.randint(30, 80)
            
            if cat == 'Health': base_score += 10
            if cat == 'Learning': base_score -= 5
            
            if risk == 'High':
                outcome = base_score + random.randint(-20, 30) # High variance
            elif risk == 'Low':
                outcome = base_score + random.randint(-5, 10) # Stability
            else:
                outcome = base_score + random.randint(-10, 15)
                
            outcome = max(0, min(100, outcome))
            
            decisions.append((
                f"{cat} Decision {_}",
                f"Option {random.choice(['A', 'B', 'C'])}",
                risk,
                random.randint(1, 10),
                outcome,
                cat
            ))
            
        cur.executemany('''
            INSERT INTO decisions (decision_type, option_chosen, risk_level, effort_level, outcome_score, category)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', decisions)
        conn.commit()
        print("Database seeded.")
    
    conn.close()

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/decision-data')
def decision_data():
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM decisions", conn)
    conn.close()
    return df.to_json(orient='records')

@app.route('/api/analysis')
def analysis():
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM decisions", conn)
    conn.close()
    
    analysis_result = analyze_data(df)
    category_dist = get_category_distribution(df)
    trends = get_outcome_trends(df)
    scorecard = get_scorecard(df)
    
    return jsonify({
        "summary": analysis_result,
        "distribution": category_dist,
        "trends": trends,
        "scorecard": scorecard
    })

@app.route('/api/ai-insights')
def ai_insights_endpoint():
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM decisions", conn)
    conn.close()
    
    analysis_result = analyze_data(df)
    summary_str = str(analysis_result)
    
    insights = get_ai_insights(summary_str)
    return jsonify({"insights": insights})

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    category = data.get('category')
    risk = data.get('risk')
    effort = data.get('effort')
    
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM decisions", conn)
    conn.close()
    
    prediction = predict_outcome(category, risk, effort, df)
    return jsonify(prediction)

@app.route('/api/ask', methods=['POST'])
def ask_ai():
    data = request.json
    question = data.get('question')
    
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM decisions", conn)
    conn.close()
    
    summary = analyze_data(df)
    answer = ask_ai_question(question, str(summary))
    
    return jsonify({"answer": answer})

if __name__ == '__main__':
    init_db()
    seed_db()
    app.run(debug=True)
