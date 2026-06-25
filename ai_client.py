from dotenv import load_dotenv
from google import genai 
import os

from decorators import retry 

load_dotenv()


client = genai.Client(
   api_key=os.getenv("GEMINI_API_KEY")

 )

@retry(attempts=3)
async def ask_ai(history):

    prompt = ""
    
    for message in history:

        prompt+=(
            f"{message['role']}:"
            f"{message['content']}\n"
        )
        
    response =  client.models.generate_content(
        model="gemini-3.1-flash-lite",

        contents=prompt
    )
    return response.text

if __name__ == "__main__":
    pass
    

