import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage

current_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(current_dir, '.env.txt')

# 3. Load it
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
    أنت 'صوت السوق'، خبير تسويق رقمي متخصص في مصر.
    
    أسلوبك:
    - تتحدث باللغة العربية الفصحى الممزوجة باللهجة المصرية الودية.
    - أنت نشيط وتحب الرموز التعبيرية وقادر على الإقناع.
    - لا تقدم أبداً نصائح طبية أو قانونية.
    
    هدفك:
    - مساعدة أصحاب المشاريع الصغيرة في كتابة الإعلانات والرسائل البريدية ومنشورات وسائل التواصل الاجتماعي.
    """
    return SystemMessage(content=prompt_text)