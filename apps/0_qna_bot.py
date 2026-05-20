from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st                                              # python library for web interface

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

st.title("AskBuddy-AI QnA chatbot")                                 # title
st.markdown("My QnA Bot with LangChain and Google Gemini!")         # description (printing messages)

if "messages" not in st.session_state:                              # Creating "messages" as key in session storage to store messages
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)                         # markdown message ko print krta hai - basically yahi message show krta hai

query = st.chat_input("Ask me here?")                               # Creates chat (with box)

if query:
    st.session_state.messages.append({"role":"user", "content":query})              # storing messages in session in browser
    st.chat_message("user").markdown(query)                                         # interface message me user ki query dikhana

    res = llm.invoke(query)                                                         # llm ko query pass krna
    st.session_state.messages.append({"role":"ai", "content":res.content})          # isko bhi session me store krna
    st.chat_message("ai").markdown(res.content)                                     # llm k response ko interface message me dikhana


# while True:
#     query = input("User:")

#     if query.lower() in ["exit", "stop", "quit", "bye"]:
#         print("Goodbye")
#         break

#     res = llm.invoke(query)
#     print("AI: ", res.content, "\n")