"""
Prompt templates for Gemini API interactions.
"""

CLASSIFICATION_PROMPT = """
Classify the following question into exactly one of these three categories:
- factual: Questions asking for facts, information, or data
- opinion: Questions asking for opinions, preferences, or subjective views
- math: Questions involving mathematical calculations or expressions

Question: "{question}"

Respond with only one word: factual, opinion, or math
"""

CONTINUATION_PROMPTS = {
    'factual': """
The user asked a factual question: "{question}"

Provide a short, informative response (1-2 sentences) that gives some relevant factual information or context about the topic. Keep it concise but engaging.
""",
    
    'opinion': """
The user asked an opinion-based question: "{question}"

Provide a short, friendly response (1-2 sentences) that acknowledges the subjective nature of the question and either adds a thoughtful comment or asks a follow-up question to continue the conversation.
""",
    
    'math': """
The user asked a math question: "{question}"

If this contains a mathematical expression that can be calculated, solve it and provide the answer. If it's too complex or unclear, simply say you can't compute it. Keep the response short and direct.
"""
}