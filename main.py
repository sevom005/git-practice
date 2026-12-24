import os
import model

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")



gemini = model.CloudModel("Gemini", api_key, 0.1)


prompt = "hello shvan how are you hello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are youhello shvan how are you"
gemini.generate_response(prompt)
gemini.generate_response(prompt)
gemini.generate_response(prompt)
print(gemini)