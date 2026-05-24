import google.generativeai as genai 

API_KEY = "AIzaSyA6NPwXqyC5uVckNuNFaDXla-pGq_wdsBY"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()

print("Chat with Gemini : Type 'exit' to quit.")
while True:
    user_input = input("You : ")
    if user_input.lower() == "exit":
        break
    chat.send_message(user_input)
    response = chat.send_message(user_input)
    print("Gemini : ", response.text)
