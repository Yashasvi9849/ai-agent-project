"""
Main entry point for the AI Agent
"""
from agent.core import Agent


def main():
    """Run the agent in interactive mode"""
    
    print("\n" + "="*60)
    print("🤖 AI AGENT WITH WEB SEARCH")
    print("="*60)
    print("\nCommands:")
    print("  - Type your question to chat")
    print("  - Type 'exit' or 'quit' to end")
    print("  - Type 'reset' to start new conversation")
    print("="*60 + "\n")
    
    # Create the agent
    agent = Agent()
    
    # Main conversation loop
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Handle special commands
            if user_input.lower() in ['exit', 'quit']:
                print("\n👋 Goodbye!\n")
                break
            
            if user_input.lower() == 'reset':
                agent = Agent()  # Create new agent (fresh conversation)
                print("\n🔄 Conversation reset!\n")
                continue
            
            if not user_input:
                continue
            
            # Send to agent and get response
            print()  # Empty line for readability
            response = agent.chat(user_input)
            print(f"\nAgent: {response}\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! (Interrupted)\n")
            break
        
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()

