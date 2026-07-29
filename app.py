import streamlit as st

from chatbot.llm import ask_llm
from chatbot.safety import check_safety

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide",
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🏥 HealthAssist AI")

    st.markdown(
        """
### Features

✅ AI-powered Healthcare Chatbot

✅ WHO + CDC Knowledge Base

✅ Retrieval-Augmented Generation (FAISS)

✅ Conversation Memory

✅ Nutrition Guidance

✅ Healthy Lifestyle Suggestions

✅ First Aid Information

✅ Emergency Detection

✅ Response Guardrails

✅ Source Citations
"""
    )

    st.divider()

    st.info(
        """
This chatbot provides educational healthcare information.

It does **NOT** provide medical diagnosis or prescribe medicines.
"""
    )

    if st.button("🗑️ Clear Conversation"):

        st.session_state.messages = []

        st.rerun()

# --------------------------------------------------
# Main Title
# --------------------------------------------------

st.title("🏥 Healthcare AI Assistant")

st.caption(
    "Ask healthcare-related questions in a safe and educational way."
)

st.warning(
    "⚠️ This chatbot is for educational purposes only and should not replace professional medical advice."
)

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []

# --------------------------------------------------
# Display Previous Messages
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# --------------------------------------------------
# User Input
# --------------------------------------------------

user_prompt = st.chat_input(
    "Ask a healthcare question..."
)

if user_prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt,
        }
    )

    with st.chat_message("user"):

        st.markdown(user_prompt)

    history = [

        f"{m['role']}: {m['content']}"

        for m in st.session_state.messages

    ]

    blocked, safety_response = check_safety(user_prompt)

    if blocked:

        answer = safety_response

        with st.chat_message("assistant"):

            st.markdown(answer)

    else:

        with st.chat_message("assistant"):

            with st.spinner("🤖 Thinking..."):

                answer = ask_llm(
                    user_prompt,
                    history,
                )

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "Built with ❤️ using Streamlit • OpenRouter • FAISS • WHO & CDC Knowledge Base"
)