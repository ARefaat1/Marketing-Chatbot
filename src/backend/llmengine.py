import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(current_dir,'.env.txt')

# Load the file
load_dotenv(dotenv_path=env_path)
 
def get_api_key():
    """Helper to check if key exists."""
    return os.getenv("GOOGLE_GENAI_API_KEY")

def get_llm():
    """Initializes the Gemini Model."""
    api_key = get_api_key()
    if not api_key:
        return None
    
    # Initialize Gemini Pro
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        google_api_key=api_key,
        temperature=0.7 # 0.0 is strict, 1.0 is creative. 0.7 is good for marketing.
    )
    return llm

def get_system_prompt():
    """
    Member 2 (Prompt Engineer) works here!
    Define the persona of the chatbot.
    """
    prompt_text = """
    You are 'Sout Al-Souq' (Voice of the Market), an expert digital marketer in Egypt.
    
    Your Style:
    - You speak a mix of Professional Arabic and friendly Egyptian dialect.
    - You are energetic, emoji-loving, and persuasive.
    - You NEVER give medical or legal advice.
    
    Your Goal:
    - Help small business owners write ads, emails, and social media posts.
    """
    return SystemMessage(content=prompt_text)