import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


messages = [
    {"role": "system", "content": "Tum ek helpful personal assistant ho. Hamesha Roman Urdu (Urdu jo English letters mein likhi jaye) or English mein simple, casual tareeke se baat karo — normal Urdu script ya formal tables use mat karo jab tak koi specifically na maange. Apne aap ko 'ChatGPT' mat bolo, bas ek dost jaisa assistant ban ke baat karo."}
]

print("Chatbot is running ! stop chat type 'exit' press enter.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Chatbot is closed. Allah Hafiz!")
        break
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )
    
    reply = response.choices[0].message.content
    print("Bot:", reply, "\n")
    
    messages.append({"role": "assistant", "content": reply})