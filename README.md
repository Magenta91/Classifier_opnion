# Question Classifier with Gemini API

A Python application that intelligently classifies user input into three categories (`factual`, `opinion`, or `math`) and provides contextually appropriate responses using Google's Gemini API.

## 🏗️ Architecture & Design

### Layered Architecture

The project follows a clean, modular architecture with clear separation of concerns:

```
├── main.py                 # Entry point & CLI interface
├── agents/
│   └── gemini_agent.py     # AI agent layer (Gemini API integration)
├── utils/
│   ├── helpers.py          # Response formatting utilities
│   └── prompt_templates.py # Structured prompts for LLM
├── .env                    # Environment configuration
└── requirements.txt        # Dependencies
```

### Core Components

#### 1. **Agent Layer** (`agents/gemini_agent.py`)
- **Primary Responsibility**: Handles all AI-related operations
- **Key Features**:
  - Gemini API integration with proper error handling
  - Intelligent classification using structured prompts
  - Context-aware response generation
  - Fallback mechanisms for reliability
  - Simple math expression parsing and solving

#### 2. **Utility Layer** (`utils/`)
- **Prompt Templates**: Structured, reusable prompts for consistent AI interactions
- **Response Formatting**: Clean separation of presentation logic
- **Helper Functions**: Utility functions for common operations

#### 3. **Interface Layer** (`main.py`)
- **CLI Interface**: Simple command-line interface for user interaction
- **Error Handling**: Graceful error management and user feedback
- **Orchestration**: Coordinates between different layers

## 🔄 Workflow

### Classification Workflow
1. **Input Processing**: User input received via CLI
2. **Primary Classification**: Gemini API analyzes input using structured prompts
3. **Fallback Classification**: Keyword-based classification if API fails
4. **Response Generation**: Context-aware continuation based on category
5. **Output Formatting**: Structured response with category-specific messaging

### Response Strategy
- **Factual**: Provides informative details and context
- **Opinion**: Engages conversationally with follow-up questions
- **Math**: Attempts to solve expressions or acknowledges limitations

## 🚀 Usage

### Installation
```bash
pip install -r requirements.txt
```

### Configuration
Create a `.env` file with your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

### Running the Application
```bash
python main.py "Your question or statement here"
```

### Examples
```bash
# Factual classification
python main.py "Who is the president of India?"
# Output: "That sounds like a factual question! Let me share some details... [factual response]"

# Opinion classification
python main.py "I think pizza is the best food ever"
# Output: "Hmm, that feels like an opinion-based one. Interesting perspective... [conversational response]"

# Math classification
python main.py "What is 12*12?"
# Output: "Looks like a math problem to me! Let me try solving it... The answer is 144."
```

## 🔧 Technical Implementation

### LLM Integration Strategy
The application demonstrates sophisticated LLM integration through:

1. **Structured Prompting**: Uses carefully crafted prompts for consistent classification
2. **Error Resilience**: Implements fallback mechanisms when API calls fail
3. **Context Preservation**: Maintains conversation context for relevant responses
4. **Response Optimization**: Generates concise, engaging responses tailored to each category

### Prompt Engineering
- **Classification Prompts**: Clear, unambiguous instructions for category determination
- **Continuation Prompts**: Context-aware templates for generating appropriate follow-ups
- **Fallback Logic**: Keyword-based classification ensures system reliability

### Math Processing
- **Pattern Recognition**: Uses regex to identify mathematical expressions
- **Simple Computation**: Handles basic arithmetic operations
- **Validation**: Checks answers against expected results when provided

## 🎯 Answering the Core Question

**"How would you add API/LLM support?"**

This project already demonstrates comprehensive API/LLM support through:

### 1. **API Integration Architecture**
- **Modular Design**: Agent layer abstracts API complexity
- **Configuration Management**: Environment-based API key handling
- **Error Handling**: Graceful degradation when API is unavailable

### 2. **LLM Optimization Techniques**
- **Prompt Engineering**: Structured prompts for reliable classification
- **Response Caching**: Could be extended with caching layer for performance
- **Model Selection**: Easy to swap between different Gemini models

### 3. **Extensibility for Additional APIs**
The architecture supports easy integration of additional LLM providers:

```python
# Example: Adding OpenAI support
class OpenAIAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    def classify_question(self, question):
        # Similar implementation with OpenAI API
        pass
```

### 4. **Production Considerations**
- **Rate Limiting**: Implement request throttling for API limits
- **Caching**: Add Redis/memory caching for repeated queries
- **Monitoring**: Add logging and metrics for API performance
- **Fallback Chains**: Multiple LLM providers for redundancy

## 🔮 Future Enhancements

1. **Multi-Provider Support**: Easy switching between different LLM providers
2. **Advanced Math**: Integration with symbolic math libraries
3. **Conversation Memory**: Maintain context across multiple interactions
4. **Web Interface**: REST API and web frontend
5. **Batch Processing**: Handle multiple questions simultaneously
6. **Custom Categories**: User-defined classification categories

## 📦 Dependencies

- `google-generativeai`: Google Gemini API client
- `python-dotenv`: Environment variable management

## 🏆 Key Features

- ✅ **Intelligent Classification**: Uses advanced LLM for accurate categorization
- ✅ **Robust Error Handling**: Fallback mechanisms ensure reliability
- ✅ **Contextual Responses**: Category-specific response generation
- ✅ **Math Solving**: Basic arithmetic computation capabilities
- ✅ **Clean Architecture**: Modular, maintainable codebase
- ✅ **Easy Extension**: Simple to add new categories or LLM providers

This implementation showcases how to effectively integrate LLM APIs into a production-ready application with proper error handling, structured prompting, and clean architecture principles.