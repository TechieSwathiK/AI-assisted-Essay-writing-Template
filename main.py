import os
from google import genai
from google.genai import types
import config
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Initialize the Gemini API client
client = genai.Client(api_key=config.GEMINI_API_KEY)

# Function to generate AI response
def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API."""
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# Step 1: Get essay details
def get_essay_details():
    print(Fore.CYAN + "\n=== AI Writing Assistant ===\n")

    # Gather user information for the essay
    topic = input(Fore.YELLOW + "What is the topic of your essay? ")
    essay_type = input(Fore.YELLOW + "What type of essay are you writing? (e.g., Argumentative, Expository, Descriptive, Persuasive, Analytical) ")
    
    # Modified section for selecting word count
    print(Fore.GREEN + "\nSelect the desired essay word count:")
    print(Fore.GREEN + "1. 300 words")
    print(Fore.GREEN + "2. 900 words")
    print(Fore.GREEN + "3. 1200 words")
    print(Fore.GREEN + "4. 2000 words")
    
    word_count_choice = input(Fore.YELLOW + "Please enter the number corresponding to your choice: ")
    word_count_dict = {"1": "300", "2": "900", "3": "1200", "4": "2000"}
    length = word_count_dict.get(word_count_choice, "300")  # Default to 300 words if invalid input

    target_audience = input(Fore.YELLOW + "Who is the target audience for your essay? (e.g., High school students, College professors) ")
    specific_points = input(Fore.YELLOW + "Do you have any specific points that must be included in the essay? ")

    # Additional details
    stance = input(Fore.YELLOW + "What is your stance on the topic? (e.g., For, Against, Neutral) ")
    references = input(Fore.YELLOW + "Are there any sources, quotes, or references you’d like to include? ")
    writing_style = input(Fore.YELLOW + "Do you have any preferences for writing style? (e.g., Formal, Conversational, Academic, Creative) ")

    # Ask for outline preference
    outline_needed = input(Fore.YELLOW + "Would you like the AI to suggest an outline first? (Yes/No) ").lower()

    # Return the gathered information
    return {
        "topic": topic,
        "essay_type": essay_type,
        "length": length,
        "target_audience": target_audience,
        "specific_points": specific_points,
        "stance": stance,
        "references": references,
        "writing_style": writing_style,
        "outline_needed": outline_needed
    }

# Step 2: Generate Essay Content











# Step 3: Feedback and Refinement
def feedback_and_refinement():
    # Get user feedback on the content
    satisfaction = input(Fore.YELLOW + "How satisfied are you with the generated content? (Rate from 1 to 5 stars): ")
    if satisfaction != "5":
        print(Fore.YELLOW + "Please provide feedback on how we can improve the content (tone, structure, etc.): ")
        feedback = input(Fore.YELLOW)
        print(Fore.CYAN + f"\nThank you for your feedback! We will refine the essay based on your input: {feedback}")
    else:
        print(Fore.CYAN + "\nThank you! The essay looks good.")

# Main Function
def run_activity():
    print(Fore.CYAN + "\nWelcome to the AI Writing Assistant!")
    
    # Get essay details from user
    details = get_essay_details()
    
    # Generate the essay content based on the details
    generate_essay_content(details)
    
    # Ask for feedback and refine
    feedback_and_refinement()

# Run the Activity
if __name__ == "__main__":
    run_activity()
