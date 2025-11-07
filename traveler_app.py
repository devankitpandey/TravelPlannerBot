import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from services.db_services import init_session_messages, init_db, fetch_db_messages, insert_message
from services.llm_services import call_llm_to_proccess

st.set_page_config(page_title="Travel Planner Bot", page_icon="✈️🌍")

###################

init_db()

###################

st.title("🌍 Travel Planner Bot ✈️")


##########################
# Chat messages from DB
##########################

chat_messages_from_db = fetch_db_messages()
## Langchain message history for better reasoning
lc_msg_history =[]
for messages in chat_messages_from_db:
    if messages['role'] == "user":
        lc_msg_history.append(HumanMessage(content=messages["content"]))
    elif messages['role'] == "ai":
        lc_msg_history.append(AIMessage(content=messages["content"]))
    elif messages["role"] == "system":
        lc_msg_history.append(SystemMessage(content=messages["content"]))

    ## chats markdown
    with st.chat_message(messages["role"]):
        st.markdown(messages["content"])

## Setting up bottom chat box
chat_txt = st.chat_input("Entry your travel query...")

if chat_txt:
    # Save user message
    insert_message("user", chat_txt)
    with st.chat_message("user"):
        st.markdown(chat_txt)

    llm_response = call_llm_to_proccess(lc_msg_history,chat_txt)
    with st.chat_message("ai"):
        st.markdown(llm_response["output"])





