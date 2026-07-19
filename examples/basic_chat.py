# Hermes Mini - Example Usage

"""
Example: Basic chat loop using HermesAgent
"""

from src.agent import HermesAgent


def mock_llm_callback(system_prompt: str, user_message: str) -> str:
    """
    Mock LLM callback for demonstration.
    Replace with actual LLM API call in production.
    """
    # In production, this would call your LLM API:
    # response = openai.ChatCompletion.create(
    #     model="gpt-4",
    #     messages=[
    #         {"role": "system", "content": system_prompt},
    #         {"role": "user", "content": user_message}
    #     ]
    # )
    # return response.choices[0].message.content
    
    return f"[Mock Response] I received: {user_message}"


def main():
    # Initialize the agent
    agent = HermesAgent(config_dir=".")
    
    print("Hermes Mini Agent initialized!")
    print(f"Loaded soul guidelines: {len(agent.soul)} chars")
    print(f"Loaded user profile: {len(agent.user_profile)} chars")
    print(f"Loaded context: {len(agent.context)} chars")
    print(f"Existing memories: {len(agent.memory)} chars")
    print("\nType 'quit' to exit\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Hermes: Goodbye!")
            break
        
        if not user_input:
            continue
        
        # Process through agent (handles memory extraction automatically)
        response = agent.chat(user_input, mock_llm_callback)
        
        print(f"Hermes: {response}\n")


if __name__ == "__main__":
    main()
