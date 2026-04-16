from google import genai
from dotenv import load_dotenv
import os


#loading the environment variables
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key=my_api_key)


def issue_generator(images, mode):
    
    if mode == "Hints":
        prompt = """
        Analyze the provided code screenshot and identify the issue.
        Do NOT give the full solution.
        Only provide helpful hints so the user can solve it themselves.
        Use markdown headings and bullet points.
        """
        
    elif mode == "Solve the problem":
        prompt = """
        Analyze the provided code screenshot and identify the issue.
        Clearly explain the problem and its cause.
        Then provide the correct solution and corrected code.
        Use markdown headings, bullet points, and code blocks.
        """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    
    return response.text