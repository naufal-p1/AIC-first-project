from google import genai 
import dotenv
import os

dotenv.load_dotenv() #call from library


client = genai.Client(api_key=os.environ["api_key"])

conv_history = []
while True:
    query = input("User: \t")

    if query.lower() == "exit":
        break

    conv_history.append({
        "role": "user",
        "parts": [{"text": query}]
    })

    response = client.models.generate_content(
        model="gemma-3-27b-it",
        contents=conv_history,
        config={
            "temperature": 0.9
        }
    )

    print("AI:\t", response.text)

    # simpan jawapan AI juga (penting!)
    conv_history.append({
        "role": "assistant",
        "parts": [{"text": response.text}]
    })

    print(response.text)