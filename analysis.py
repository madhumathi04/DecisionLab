import pandas as pd

def analyze_data(df):
    """
    Analyzes the decision dataframe and returns summary statistics and insights.
    """
    if df.empty:
        return {
            "total_decisions": 0,
            "average_score": 0,
            "best_category": "N/A",
            "worst_category": "N/A",
            "risk_analysis": {},
            "category_ranking": [],
            "intelligence_summary": [],
            "key_insights": [],
            "recommendations": []
        }

    # Basic Metrics
    total_decisions = len(df)
    average_score = round(df['outcome_score'].mean(), 2)

    # Category Analysis
    category_group = df.groupby('category')['outcome_score'].mean()
    if not category_group.empty:
        best_category = category_group.idxmax()
        best_score = round(category_group.max(), 2)
        worst_category = category_group.idxmin()
        worst_score = round(category_group.min(), 2)
    else:
        best_category = "N/A"
        worst_category = "N/A"
        best_score = 0
        worst_score = 0
    
    # Category Ranking
    category_ranking = category_group.sort_values(ascending=False).to_dict()

    # Risk Analysis (Average score by risk level)
    risk_analysis = df.groupby('risk_level')['outcome_score'].mean().to_dict()
    
    # --- Narrative Generation ---
    
    # 1. Intelligence Summary Points
    summary_points = []
    summary_points.append(f"{best_category} decisions produce the highest average outcomes (Score: {best_score})")
    summary_points.append(f"{worst_category} decisions produce the lowest outcomes (Score: {worst_score})")
    
    if 'Low' in risk_analysis and 'High' in risk_analysis:
        diff = risk_analysis['Low'] - risk_analysis['High']
        if diff > 0:
            summary_points.append(f"Low-risk decisions outperform high-risk decisions by {round(diff, 1)} points")
        else:
            summary_points.append(f"High-risk decisions outperform low-risk decisions by {round(abs(diff), 1)} points")
            
    summary_points.append("Data indicates significant variance based on decision category")

    # 2. Key Insights
    key_insights = []
    key_insights.append(f"{best_category} category has the highest success rate ({best_score} avg score)")
    key_insights.append(f"{worst_category} category lags behind with a {worst_score} avg score")
    
    if total_decisions > 50:
        key_insights.append("Sample size is sufficient to identify reliable patterns")
    else:
        key_insights.append("More data needed for robust stability analysis")

    # 3. Recommendations
    recommendations = []
    recommendations.append(f"Prioritize {best_category} decisions for optimal long-term outcomes.")
    recommendations.append(f"Investigate decision process in {worst_category} to improve scores.")
    
    sorted_cats = category_group.sort_values(ascending=False).index.tolist()
    if len(sorted_cats) > 2:
        recommendations.append(f"Consider increasing focus on {sorted_cats[1]} as a strong alternative.")

    return {
        "total_decisions": total_decisions,
        "average_score": average_score,
        "best_category": best_category,
        "worst_category": worst_category,
        "risk_analysis": {k: round(v, 2) for k, v in risk_analysis.items()},
        "category_ranking": {k: round(v, 2) for k, v in category_ranking.items()},
        "intelligence_summary": summary_points,
        "key_insights": key_insights,
        "recommendations": recommendations
    }

def get_category_distribution(df):
    if df.empty:
        return {}
    return df['category'].value_counts().to_dict()

def get_outcome_trends(df):
    if df.empty:
        return []
    # Return last 20 outcomes for trend line
    return df[['id', 'outcome_score']].tail(20).to_dict(orient='records')

def get_scorecard(df):
    """
    Generates a structured scorecard with effectiveness levels.
    """
    if df.empty:
        return []
        
    category_group = df.groupby('category')['outcome_score'].mean().sort_values(ascending=False)
    
    scorecard = []
    for cat, score in category_group.items():
        score = round(score, 2)
        if score >= 53:
            level = "High"
        elif score >= 50:
            level = "Medium"
        else:
            level = "Low"
            
        scorecard.append({
            "category": cat,
            "avg_score": score,
            "effectiveness": level
        })
    
    return scorecard

def predict_outcome(category, risk_level, effort_level, df):
    """
    Simulates a decision outcome based on similar historical records.
    """
    if df.empty:
        return {"score": 0, "explanation": "No data available for prediction."}
        
    # 1. Base Score from Category Average
    cat_avg = df[df['category'] == category]['outcome_score'].mean()
    if pd.isna(cat_avg):
        cat_avg = df['outcome_score'].mean() # Fallback to global avg
        
    # 2. Risk Adjustment
    risk_avg = df[df['risk_level'] == risk_level]['outcome_score'].mean()
    global_avg = df['outcome_score'].mean()
    
    risk_factor = 0
    if not pd.isna(risk_avg):
        risk_factor = risk_avg - global_avg
        
    # 3. Calculate Prediction
    predicted_score = cat_avg + risk_factor
    
    # Clamp to 1-100
    predicted_score = max(1, min(100, predicted_score))
    
    # 4. Generate Explanation
    explanation = f"Based on historical data, {category} decisions with {risk_level} risk typically perform around {round(predicted_score, 1)}."
    
    if predicted_score > 60:
        performance = "Excellent"
    elif predicted_score > 50:
        performance = "Above Average"
    elif predicted_score > 40:
        performance = "Average"
    else:
        performance = "Below Average"
        
    return {
        "predicted_score": round(predicted_score, 1),
        "performance": performance,
        "explanation": explanation
    }
