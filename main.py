import asyncio 

from ai_client import ask_ai 
from history_manger import load_history, save_history
from models import Message
from datetime import datetime
from streaming import stream_text


async def main():

    history = load_history()
    
    while True:



        question = input("You: ")
        if question.lower() == "exit":
            break

        message = Message(
            role="user",
            content=question,
            tokens_used=0,
            timestamp=datetime.now().isoformat()
        )

        history.append(
            message.model_dump()
        )

        save_history(history)

        answer = await ask_ai(history)

        print(answer)
        print(type(answer))
        

        message  = Message(
            role="user",
            content=question,
            tokens_used=0,
            timestamp=datetime.now().isoformat()

        )
        history.append(
            message.model_dump()
        )

        save_history(history)



        print("AI: ", end="")
        for char in stream_text(answer):
            print(char, end="", flush=True)

        print()

asyncio.run(main())    
         