#!/usr/bin/env python3
"""
Main entry point for the question classifier.
Usage: python main.py "Your question here"
"""

import sys
import os
from agents.gemini_agent import GeminiAgent
from utils.helpers import format_response

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py \"Your question here\"")
        sys.exit(1)
    
    question = sys.argv[1]
    
    try:
        agent = GeminiAgent()
        category, continuation = agent.classify_and_respond(question)
        response = format_response(category, continuation)
        print(response)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()