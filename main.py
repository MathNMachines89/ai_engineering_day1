import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_ai_response(user_query: str) -> str:
    """
    Send user query to OpenAI API and return the response.
    """
    # Initialize OpenAI client
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    try:
        # Make API call to OpenAI
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": user_query}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        # Extract and return the response content
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    """
    Main application loop for the AI chatbot.
    """
    print("Simple AI Application")
    print("Type 'quit' or 'exit' to end the session.\n")
    
    # Check if API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key:")
        print("OPENAI_API_KEY=your_api_key_here")
        return
    
    while True:
        # Get user input
        user_query = input("You: ").strip()
        
        # Check for exit commands
        if user_query.lower() in ['quit', 'exit']:
            print("Goodbye!")
            break
            
        # Skip empty queries
        if not user_query:
            continue
            
        # Get AI response
        print("AI: ", end="")
        ai_response = get_ai_response(user_query)
        print(ai_response)
        print()

if __name__ == "__main__":
    main()
