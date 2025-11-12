"""
Example usage of the Strategic Decision Analysis Agent

This script demonstrates how to use the agent to analyze a business decision
using the Roger Martin and Mike Maples Jr. frameworks.
"""

from strategic_decision_agent import create_agent


def main():
    """
    Main function demonstrating the Strategic Decision Agent.
    """
    # Create the agent
    print("Initializing Strategic Decision Agent...")
    agent = create_agent(model_name="gpt-4o-mini", temperature=0.7)
    print("Agent initialized successfully!\n")
    print("=" * 80)

    # Example decision from the user's prompt
    decision = """
A Structural Engineering Company takes the Decision to invest 10% of its yearly
profits to R&D and to hire a top engineering professor with a PhD to lead its
innovation department.
    """.strip()

    print("\nDECISION TO ANALYZE:")
    print("-" * 80)
    print(decision)
    print("-" * 80)

    # Analyze the decision
    print("\n\nANALYZING DECISION...")
    print("=" * 80)

    analysis = agent.analyze(decision)

    print("\n\nSTRATEGIC ANALYSIS:")
    print("=" * 80)
    print(analysis)
    print("=" * 80)

    # Interactive mode
    print("\n\n" + "=" * 80)
    print("INTERACTIVE MODE - Enter your own decisions to analyze")
    print("=" * 80)
    print("(Type 'quit' or 'exit' to stop)\n")

    while True:
        user_decision = input("\nEnter a business decision to analyze: ").strip()

        if user_decision.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using the Strategic Decision Agent!")
            break

        if not user_decision:
            print("Please enter a decision to analyze.")
            continue

        print("\n" + "-" * 80)
        print("ANALYZING YOUR DECISION...")
        print("-" * 80)

        analysis = agent.analyze(user_decision)

        print("\n" + analysis)
        print("-" * 80)


if __name__ == "__main__":
    main()
