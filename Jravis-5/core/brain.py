from ai.gemini_ai import ask_gemini

def ask_brain(user_query):
    """
    This function acts as the central logic unit.
    It takes input and decides how to process it using Gemini.
    """
    if not user_query:
        return "I didn't hear anything. Could you repeat that?"

    # Send the user's request to the Gemini AI module
    print(f"Brain is thinking about: {user_query}...")
    response = ask_gemini(user_query)
    
    return response

# This allows you to test the brain independently
if __name__ == "__main__":
    test_query = "What is the weather in Bhubaneswar?"
    print(f"Test Response: {ask_brain(test_query)}")