"""
Helper functions for formatting responses.
"""

def format_response(category, continuation):
    """Format the final response based on category and continuation."""
    
    category_responses = {
        'factual': "That sounds like a factual question! Let me share some details...",
        'opinion': "Hmm, that feels like an opinion-based one. Interesting perspective...",
        'math': "Looks like a math problem to me! Let me try solving it..."
    }
    
    intro = category_responses.get(category, "Let me think about that...")
    return f"{intro} {continuation}"