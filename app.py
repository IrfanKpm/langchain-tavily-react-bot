
import streamlit as st
from agent import build_agent

agent = build_agent()

st.set_page_config(
    page_title="ReAct AI Assistant",
    page_icon="🤖"
)

st.title("🤖 ReAct AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
if query := st.chat_input("Ask something..."):

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = agent.invoke({
                "messages": [
                    {"role": "user", "content": query}
                ]
            })

            content = response["messages"][-1].content

            # Extract text from Gemini response
            if isinstance(content, list):
                answer = "".join(
                    block["text"]
                    for block in content
                    if isinstance(block, dict)
                    and block.get("type") == "text"
                )
            else:
                answer = content

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
