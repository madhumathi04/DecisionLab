document.addEventListener('DOMContentLoaded', () => {
    fetchAnalysis();
    setupSimulator();
    setupAIChat();
});

async function fetchAnalysis() {
    try {
        const response = await fetch('/api/analysis');
        const data = await response.json();
        
        updateMetrics(data.summary);
        updateNarrative(data.summary);
        updateScorecard(data.scorecard); // New
        initCharts(data);
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

function updateMetrics(summary) {
    document.getElementById('total-decisions').textContent = summary.total_decisions;
    document.getElementById('avg-score').textContent = summary.average_score;
    document.getElementById('best-category').textContent = summary.best_category;
    document.getElementById('worst-category').textContent = summary.worst_category;
}

function updateNarrative(summary) {
    // 1. Intelligence Summary
    const summaryList = document.createElement('ul');
    summary.intelligence_summary.forEach(point => {
        const li = document.createElement('li');
        li.textContent = point;
        summaryList.appendChild(li);
    });
    
    const summaryContent = document.getElementById('intelligence-summary-content');
    summaryContent.innerHTML = '';
    summaryContent.appendChild(summaryList);

    // 2. Summary Recommendation
    if (summary.recommendations.length > 0) {
        document.getElementById('summary-rec').textContent = `Recommendation: ${summary.recommendations[0]}`;
    }

    // 3. Key Insights List
    const keyInsightsList = document.getElementById('key-insights-list');
    keyInsightsList.innerHTML = '';
    summary.key_insights.forEach(insight => {
        const li = document.createElement('li');
        li.textContent = insight;
        keyInsightsList.appendChild(li);
    });

    // 4. Recommendations List
    const recList = document.getElementById('recommendations-list');
    recList.innerHTML = '';
    summary.recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        recList.appendChild(li);
    });
}

function updateScorecard(scorecard) {
    const tbody = document.getElementById('scorecard-body');
    tbody.innerHTML = '';
    
    scorecard.forEach(item => {
        const row = document.createElement('tr');
        
        let badgeClass = 'badge-low';
        if (item.effectiveness === 'High') badgeClass = 'badge-high';
        else if (item.effectiveness === 'Medium') badgeClass = 'badge-medium';
        
        row.innerHTML = `
            <td>${item.category}</td>
            <td style="font-weight: bold;">${item.avg_score}</td>
            <td><span class="badge ${badgeClass}">${item.effectiveness}</span></td>
        `;
        tbody.appendChild(row);
    });
}

function setupSimulator() {
    const slider = document.getElementById('sim-effort');
    const display = document.getElementById('effort-val');
    slider.oninput = function() { display.textContent = this.value; }
    
    document.getElementById('predict-btn').addEventListener('click', async () => {
        const category = document.getElementById('sim-category').value;
        const risk = document.getElementById('sim-risk').value;
        const effort = parseInt(slider.value);
        
        const btn = document.getElementById('predict-btn');
        btn.textContent = 'Predicting...';
        btn.disabled = true;
        
        try {
            const response = await fetch('/api/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ category, risk, effort })
            });
            const result = await response.json();
            
            document.getElementById('pred-score').textContent = result.predicted_score;
            document.getElementById('pred-perf').textContent = result.performance;
            document.getElementById('pred-explain').textContent = result.explanation;
            
            // Color coding
            const scoreVal = result.predicted_score;
            const scoreEl = document.getElementById('pred-score');
            if (scoreVal >= 60) scoreEl.style.color = '#10b981';
            else if (scoreVal >= 40) scoreEl.style.color = '#f59e0b';
            else scoreEl.style.color = '#ef4444';
            
            document.getElementById('prediction-result').style.display = 'block';
        } catch (error) {
            console.error(error);
        } finally {
            btn.textContent = 'Predict Outcome';
            btn.disabled = false;
        }
    });
}

function setupAIChat() {
    const input = document.getElementById('ai-question');
    const askBtn = document.getElementById('ask-btn');
    const content = document.getElementById('insights-content');
    const genBtn = document.getElementById('generate-btn');

    async function handleAsk() {
        const question = input.value.trim();
        if (!question) return;
        
        askBtn.disabled = true;
        askBtn.textContent = 'Asking...';
        content.innerHTML = '<p class="placeholder-text">Thinking...</p>';
        
        try {
            const response = await fetch('/api/ask', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question })
            });
            const data = await response.json();
            
             if (typeof marked !== 'undefined') {
                content.innerHTML = marked.parse(data.answer);
            } else {
                content.innerHTML = data.answer;
            }
        } catch (error) {
            content.textContent = "Error communicating with AI.";
        } finally {
            askBtn.disabled = false;
            askBtn.textContent = 'Ask';
        }
    }

    askBtn.addEventListener('click', handleAsk);
    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleAsk();
    });
    
    // Existing Report Generation
    genBtn.addEventListener('click', async () => {
        genBtn.disabled = true;
        genBtn.textContent = 'Generating...';
        content.innerHTML = '<p class="placeholder-text">Generating full report...</p>';

        try {
            const response = await fetch('/api/ai-insights');
            const data = await response.json();
            
            if (typeof marked !== 'undefined') {
                content.innerHTML = marked.parse(data.insights);
            } else {
                content.innerHTML = data.insights.replace(/\n/g, '<br>');
            }
        } catch (error) {
            content.innerHTML = '<p style="color: red;">Failed to generate insights.</p>';
        } finally {
            genBtn.disabled = false;
            genBtn.textContent = 'Generate Full Analysis Report';
        }
    });
}

function initCharts(data) {
    // Bar Chart
    const ctxCategory = document.getElementById('categoryChart').getContext('2d');
    if (window.myCategoryChart) window.myCategoryChart.destroy();

    window.myCategoryChart = new Chart(ctxCategory, {
        type: 'bar',
        data: {
            labels: Object.keys(data.summary.category_ranking),
            datasets: [{
                label: 'Avg Score',
                data: Object.values(data.summary.category_ranking),
                backgroundColor: '#3b82f6',
                borderRadius: 4
            }]
        },
        options: { responsive: true, scales: { y: { beginAtZero: true, max: 100 } } }
    });

    // Pie Chart
    const ctxDist = document.getElementById('distributionChart').getContext('2d');
    new Chart(ctxDist, {
        type: 'doughnut',
        data: {
            labels: Object.keys(data.distribution),
            datasets: [{
                data: Object.values(data.distribution),
                backgroundColor: ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899']
            }]
        },
        options: { responsive: true }
    });

    // Line Chart
    const ctxTrend = document.getElementById('trendChart').getContext('2d');
    new Chart(ctxTrend, {
        type: 'line',
        data: {
            labels: data.trends.map(t => `Dec ${t.id}`),
            datasets: [{
                label: 'Outcome Score',
                data: data.trends.map(t => t.outcome_score),
                borderColor: '#10b981',
                tension: 0.3,
                fill: true,
                backgroundColor: 'rgba(16, 185, 129, 0.1)'
            }]
        },
        options: { responsive: true, scales: { y: { beginAtZero: true, max: 100 } } }
    });
}
