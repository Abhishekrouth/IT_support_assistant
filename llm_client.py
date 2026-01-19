import os 
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

system_prompt = f"""

You are an IT support assistant, check the incidents table and systems table 
and resolve the query by taking refrence of faiss database.
"""

def llm_generate(user_input):
    response = model.generate_content(

        f"{system_prompt}\nUser: {user_input}"
    )

    return response.text.strip()
