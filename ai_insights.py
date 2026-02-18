import requests
import json
import base64

# Hardcoded API Key as requested
NVIDIA_API_KEY = "your-api-key"

def get_ai_insights(analysis_summary):
    """
    Generates structured insights using NVIDIA API.
    """
    return call_nvidia_api(
        "You are an AI decision intelligence analyst for DecisionLab. "
        "Analyze this summary and provide structured insights (Key Finding, Risk Pattern, Interpretation, Recommendation). "
        "Keep it grounded in the data.",
        f"Dataset Summary: {analysis_summary}"
    )

def ask_ai_question(question, context_summary):
    """
    Answers a specific user question based on the decision data context.
    """
    prompt = (
        "You are an AI assistant for DecisionLab. A user is asking a question about the decision data.\n"
        "Use the provided data summary to answer accurately and concisely.\n"
        "If the answer isn't in the data, say so.\n\n"
        f"Data Context: {context_summary}\n\n"
        f"User Question: {question}"
    )
    
    return call_nvidia_api(
        "You are a helpful data analyst assistant. Answer the user's question based on the provided data summary.",
        prompt
    )

def call_nvidia_api(system_msg, user_msg):
    invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Accept": "application/json"
    }
    
    payload = {
        "model": "google/gemma-3-27b-it",
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg}
        ],
        "max_tokens": 1024,
        "temperature": 0.2,
        "top_p": 0.7,
        "stream": False
    }

    try:
        response = requests.post(invoke_url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'choices' in data and len(data['choices']) > 0:
            return data['choices'][0]['message']['content']
        else:
            return "No response from AI."
            
    except Exception as e:
        return f"AI Service Error: {str(e)}"
