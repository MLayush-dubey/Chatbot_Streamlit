import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

#loading the env file--> basically reads the .env file containing the api
load_dotenv()  #since .env is in the same directory as chatbot.py, we dont need to mention the path

#setting up streamlit config
st.set_page_config(
    page_title = "Chatbot",
    page_icon = "🤖",
    layout = "centered"
)

st.title("Ayush's AI ChatBot")


#initiate chat history
if "chat_history" not in st.session_state:  #use this when u wanna retain some info between reruns
    st.session_state.chat_history = []  #when streamlit is run for the first time, this is run and not after that since chat_history is created

#doing this because streamlit reruns the entire code from top to bottom
#whenever there is any interaction like sending a message etc, this will make the
#chat_history = [] as empty list without storing anything


#display chat history
for message in st.session_state.chat_history:
    st.chat_message(message['role'])
    st.markdown(message['content'])

#llm initiate
llm = ChatGroq(
    model = "groq/compound",
    temperature=0.0,
)

#input box
user_input = st.chat_input("Ask Chatbot...")

if user_input:
    st.chat_message("user").markdown(user_input) #This is a special UI element in Streamlit that visually separates each user's message from the assistant's.
    #.markdown basically displays it in a rich formatted text
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    response = llm.invoke(  #basically we are unpacking this as the first item
        input = [{"role": "system", "content": "You are a helpful assistant"}, *st.session_state.chat_history]
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
