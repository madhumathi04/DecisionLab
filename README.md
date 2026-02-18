# DecisionLab - Decision Intelligence Platform

**DecisionLab** is an advanced analytics platform designed to solve the complexity of decision-making by analyzing outcome patterns across different life domains (Health, Finance, Career, etc.).

## 🚀 Purpose

The primary purpose of DecisionLab is to **transform subjective decision-making into data-driven intelligence**.

Human decision-making is often flawed due to cognitive biases, lack of feedback loops, and poor tracking of outcomes. DecisionLab provides a structured environment to:
- **Log** decisions and their parameters (Risk, Effort, Category).
- **Track** actual outcomes against expectations.
- **Analyze** effectiveness using statistical methods.
- **Simulate** future decisions based on historical performance.
- **Generate AI Insights** to provide actionable recommendations.

## ❓ What Problem It Solves

Most people and organizations make decisions but rarely analyze *how* well they make them. Use cases include:
- **Blind Spots**: "Why do my financial decisions properly succeed, but my career moves often fail?"
- **Risk Mismanagement**: "Am I taking too much risk for too little reward?"
- **Effort vs. Reward**: "Are high-effort projects actually yielding better results?"

DecisionLab solves this by creating a **Feedback Loop** where past decisions inform future strategies, ultimately increasing the "Win Rate" of your choices.

## 🏗️ Architecture

DecisionLab follows a lightweight, modern web architecture:

### **Backend (Python/Flask)**
- **Flask**: Serves the application and REST API endpoints.
- **SQLite**: A robust, serverless SQL database to store decision logs and outcome data.
- **Pandas**: Used for high-performance data manipulation and statistical analysis (correlation, ranking, trends).
- **AI Integration**: Custom modules (`ai_insights.py`) that generate narrative analysis based on raw data patterns.

### **Frontend (HTML5/CSS3/JS)**
- **Dashboard**: A responsive, grid-based UI for visualizing data.
- **Chart.js**: Renders interactive visualizations (Category Performance, Outcome Trends, Distribution).
- **Markdown Rendering**: Formats AI-generated insights into readable, structured reports.
- **Interactive Simulator**: A client-side tool to input hypothetical scenarios and get server-side predictions.

## ⚙️ How It Works

1.  **Data Ingestion**:
    - The system starts with a seed database of 150+ decision records (or you can log your own).
    - Each decision tracks: *Category, Risk Level, Effort (1-10), Outcome Score (0-100)*.

2.  **Analysis Engine**:
    - When you load the dashboard, the backend `analysis.py` module computes:
        - **Category Ranking**: Which domains have the highest average success?
        - **Effectiveness Score**: A weighted metric combining outcome score and consistency.
        - **Trend Analysis**: How decision quality is evolving over time.

3.  **AI Insight Generation**:
    - The system aggregates the statistical findings and passes them to the AI module.
    - It generates a **Human-Readable Report** identifying strengths, weaknesses, and hidden patterns (e.g., "You excel at Low-Risk Health decisions but struggle with High-Risk Financial moves").

4.  **Simulation Loop**:
    - Users can use the **Decision Simulator** to test a scenario (e.g., "High Risk Career Move with Level 8 Effort").
    - The platform predicts the likely outcome score based on your personal historical data in that specific category.

## 📦 Getting Started

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application**:
    ```bash
    python app.py
    ```

3.  **Access Dashboard**:
    Open your browser and navigate to `http://127.0.0.1:5000`.

---
*Built for the Future of Personal Intelligence.*
