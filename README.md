# Strategic Decision Analysis Agent

A simple AI agent built with LangChain Expression Language (LCEL) for learning purposes. This agent analyzes business decisions to determine if they are truly strategic.

## Frameworks Used

The agent combines two strategic frameworks:

### Roger Martin's Strategic Decision Tests
1. **The Opposite Test**: If the opposite decision is a rational alternative (not obviously stupid), the decision has strategic potential
2. **The Replication Test**: If competitors can't or won't easily replicate it, the decision has strategic potential

### Mike Maples Jr.'s Pattern Breakers Framework
1. **Non-Consensus Test**: The decision goes against conventional wisdom
2. **Right Test**: The decision generates superior results (requires market validation)

## Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Setup

1. **Navigate to the project directory:**
   ```bash
   cd /mnt/c/Users/jgomez/Dropbox/learning_ai
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key (IMPORTANTE - Seguridad):**

   a. Copy the example file:
   ```bash
   cp .env.example .env
   ```

   b. Edit `.env` and add your real API key:
   ```bash
   OPENAI_API_KEY=your_actual_api_key_here
   ```

   **🔒 Security Notes:**
   - NEVER commit your `.env` file to git (already protected by `.gitignore`)
   - NEVER share your API key publicly
   - The `.env.example` file is safe to commit (no real keys)

## Usage

### Interactive Mode

Run the example script which includes an interactive mode:

```bash
cd src
python example.py
```

This will:
1. First analyze the structural engineering company example
2. Then enter interactive mode where you can type your own decisions
3. Type 'quit' or 'exit' to stop

### Using in Your Code

```python
from strategic_decision_agent import create_agent

# Create the agent
agent = create_agent()

# Your decision
decision = """
A manufacturing company decides to invest 10% of yearly profits
in R&D and hire a PhD professor to lead innovation.
"""

# Get analysis
analysis = agent.analyze(decision)
print(analysis)
```

### Customize Model Settings

```python
# Use different model or temperature
agent = create_agent(
    model_name="gpt-4o-mini",  # or "gpt-4"
    temperature=0.7  # 0.0 = focused, 1.0 = creative
)
```

## Project Structure

```
learning_ai/
├── .env                          # Your OpenAI API key (NEVER commit!)
├── .env.example                  # Template for .env file (safe to commit)
├── .gitignore                    # Protects sensitive files
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── src/
│   ├── strategic_decision_agent.py  # Main agent (LCEL implementation)
│   └── example.py                   # Interactive example script
└── venv/                         # Virtual environment (after setup)
```

## Example Analysis

**Input Decision:**
```
A Structural Engineering Company takes the Decision to invest 10% of its yearly
profits to R&D and to hire a top engineering professor with a PhD to lead its
innovation department.
```

**Analysis Output Structure:**

The agent evaluates the decision using four tests:

1. **Opposite Test (RM)**: Is not investing in R&D a rational alternative?
2. **Replication Test (RM)**: Can competitors easily replicate this?
3. **Non-Consensus Test (MM,Jr)**: Does this go against industry norms?
4. **Right Test (MM,Jr)**: What's the potential for success?
5. **Conclusion**: Does the decision have strategic potential?

## How LCEL Works

The agent uses LangChain Expression Language to create a simple chain:

```python
chain = (
    {"decision": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)
```

**Chain Flow:**
1. Input: Business decision text
2. Prompt Template: Structures the request with strategic frameworks
3. LLM: OpenAI model processes the decision
4. Output Parser: Returns formatted analysis

## Learning Resources

- **Roger Martin**: "Playing to Win: How Strategy Really Works"
- **Mike Maples Jr.**: "Pattern Breakers: Why Some Start-Ups Change the Future"
- **LangChain LCEL**: https://python.langchain.com/docs/expression_language/

## Security Best Practices

### ✅ What We Do for Security

1. **Environment Variables**: API keys are stored in `.env` file, NOT in code
2. **Git Protection**: `.gitignore` prevents committing sensitive files
3. **Validation**: Code checks if API key exists before running
4. **Example Template**: `.env.example` shows structure without real keys

### ⚠️ Never Do This

```python
# ❌ BAD - Never hardcode API keys in code
api_key = "sk-proj-abc123..."

# ✅ GOOD - Always use environment variables
api_key = os.getenv("OPENAI_API_KEY")
```

## Troubleshooting

**"ModuleNotFoundError"**
- Activate your virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**"OPENAI_API_KEY not found in environment variables"**
- Make sure you created the `.env` file (copy from `.env.example`)
- Check your `.env` file contains `OPENAI_API_KEY=your_key`
- Ensure `.env` is in the project root directory (not in `src/`)

**Rate limit errors**
- Wait a few moments between requests
- OpenAI has rate limits on API calls

## License

This is a learning project for educational purposes.
