from dotenv import load_dotenv
load_dotenv()
# yaha tk ka code likhne se hum .env file ka koi bhi api key easily use kr skte hain

from langchain.chat_models import init_chat_model

model = init_chat_model("google_genai:gemini-2.5-flash-lite")
response = model.invoke("Tell me why some people use angular instead of react in development?")
print(response.content)