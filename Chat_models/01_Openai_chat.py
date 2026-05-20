from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation",
    huggingfacehub_api_token="YOUR_HF_TOKEN"
)

print(llm.invoke("tell me genai roadmap"))