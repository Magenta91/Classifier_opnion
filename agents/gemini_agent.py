"""
Gemini API agent for question classification and response generation.
"""

import os
import re
import google.generativeai as genai
from dotenv import load_dotenv
from utils.prompt_templates import CLASSIFICATION_PROMPT, CONTINUATION_PROMPTS

# Load environment variables
load_dotenv()

class GeminiAgent:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def classify_question(self, question):
        """Classify question into factual, opinion, or math category."""
        prompt = CLASSIFICATION_PROMPT.format(question=question)
        
        try:
            response = self.model.generate_content(prompt)
            category = response.text.strip().lower()
            
            # Ensure we get a valid category
            if category not in ['factual', 'opinion', 'math']:
                # Fallback classification based on keywords
                return self._fallback_classification(question)
            
            return category
        except Exception as e:
            print(f"Classification error: {e}")
            return self._fallback_classification(question)
    
    def _fallback_classification(self, question):
        """Simple keyword-based fallback classification."""
        question_lower = question.lower()
        
        # Math indicators
        math_patterns = [r'\d+[\+\-\*\/\=]\d+', r'calculate', r'solve', r'equals?', r'what is \d+']
        if any(re.search(pattern, question_lower) for pattern in math_patterns):
            return 'math'
        
        # Opinion indicators
        opinion_words = ['think', 'believe', 'opinion', 'feel', 'should', 'better', 'worse', 'prefer']
        if any(word in question_lower for word in opinion_words):
            return 'opinion'
        
        # Default to factual
        return 'factual'
    
    def generate_continuation(self, question, category):
        """Generate appropriate continuation based on category."""
        prompt = CONTINUATION_PROMPTS[category].format(question=question)
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Continuation error: {e}")
            return self._fallback_continuation(question, category)
    
    def _fallback_continuation(self, question, category):
        """Provide fallback continuations when API fails."""
        fallbacks = {
            'factual': "Here's what I know about that topic...",
            'opinion': "That's definitely something worth discussing further!",
            'math': self._try_simple_math(question)
        }
        return fallbacks.get(category, "Let me think about that...")
    
    def _try_simple_math(self, question):
        """Attempt to solve simple math expressions."""
        # Extract simple math expressions
        math_pattern = r'(\d+)\s*[\*x]\s*(\d+)\s*=?\s*(\d+)?'
        match = re.search(math_pattern, question)
        
        if match:
            num1, num2 = int(match.group(1)), int(match.group(2))
            result = num1 * num2
            if match.group(3):  # If there's an expected answer
                expected = int(match.group(3))
                if result == expected:
                    return f"Yes, {num1} × {num2} = {result}!"
                else:
                    return f"Actually, {num1} × {num2} = {result}, not {expected}."
            return f"The answer is {result}."
        
        return "I can't compute that specific expression right now."
    
    def classify_and_respond(self, question):
        """Main method to classify question and generate continuation."""
        category = self.classify_question(question)
        continuation = self.generate_continuation(question, category)
        return category, continuation