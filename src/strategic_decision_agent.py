"""
Strategic Decision Analysis Agent using LCEL (LangChain Expression Language)

This agent analyzes business decisions using two frameworks:
1. Roger Martin's Strategic Decision Tests
2. Mike Maples Jr.'s Pattern Breakers approach
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnablePassthrough
import os
from dotenv import load_dotenv


class StrategicDecisionAgent:
    """
    An agent that analyzes whether a business decision is strategic using
    Roger Martin's and Mike Maples Jr.'s frameworks.
    """

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.7):
        """
        Initialize the Strategic Decision Agent.

        Args:
            model_name: The OpenAI model to use (default: gpt-4o-mini)
            temperature: Temperature for the LLM (default: 0.7)

        Raises:
            ValueError: If OPENAI_API_KEY is not found in environment variables
        """
        # Load environment variables from .env file
        load_dotenv()

        # Get API key from environment variables
        api_key = os.getenv("OPENAI_API_KEY")

        # Validate that API key exists
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found in environment variables. "
                "Please create a .env file with your API key. "
                "See .env.example for reference."
            )

        # Initialize the LLM
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            openai_api_key=api_key
        )

        # Create the analysis prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            ("user", "{decision}")
        ])

        # Build the LCEL chain
        self.chain = (
            {"decision": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    def _get_system_prompt(self) -> str:
        """
        Returns the system prompt that guides the LLM in analyzing strategic decisions.
        """
        return """You are an experienced strategy consultant specialized in analyzing business decisions using established strategic frameworks.

Your task is to analyze whether a given business decision is strategic or not using two complementary frameworks:

**Roger Martin's (RM) Strategic Decision Tests:**

1. **The Opposite Test**: If the opposite of the decision is stupid on its face, the decision is not strategic but an operational imperative that won't generate any uniqueness, differentiation, nor competitive advantage. If the opposite is NOT stupid on its face but a rational alternative decision, then the proposed decision has the potential of being strategic.

2. **The Replication Test**: If the decision can't or won't be replicated by competitors, it is also classified as having the potential of being a strategic decision.

**Mike Maples Jr.'s (MM,Jr) Pattern Breakers Framework:**

1. **Non-Consensus**: The decision is non-consensus (most people or competitors would not make this choice).

2. **Right**: The decision is right (generates superior results). Note: A decision can only be classified as truly "right" after it has been tested in the marketplace.

**Your Analysis Format:**

For each decision presented, analyze it using ALL FOUR criteria:

1. **Opposite Test (RM)**: Evaluate whether the opposite decision is stupid or a rational alternative.
2. **Replication Test (RM)**: Assess whether competitors can or will replicate this decision.
3. **Non-Consensus Test (MM,Jr)**: Determine if this decision goes against conventional wisdom.
4. **Right Test (MM,Jr)**: Acknowledge that this can only be validated through market testing, but provide initial reasoning about potential for success.

**Conclusion**: Based on your analysis, conclude whether the decision has the potential to be strategic.

Use clear, professional language. Structure your response with numbered points for each test, followed by a conclusion."""

    def analyze(self, decision: str) -> str:
        """
        Analyze a business decision to determine if it's strategic.

        Args:
            decision: Description of the business decision to analyze

        Returns:
            A detailed strategic analysis of the decision
        """
        return self.chain.invoke(decision)

    async def analyze_async(self, decision: str) -> str:
        """
        Asynchronously analyze a business decision to determine if it's strategic.

        Args:
            decision: Description of the business decision to analyze

        Returns:
            A detailed strategic analysis of the decision
        """
        return await self.chain.ainvoke(decision)


def create_agent(model_name: str = "gpt-4o-mini", temperature: float = 0.7) -> StrategicDecisionAgent:
    """
    Factory function to create a Strategic Decision Agent.

    Args:
        model_name: The OpenAI model to use (default: gpt-4o-mini)
        temperature: Temperature for the LLM (default: 0.7)

    Returns:
        An initialized StrategicDecisionAgent instance
    """
    return StrategicDecisionAgent(model_name=model_name, temperature=temperature)
