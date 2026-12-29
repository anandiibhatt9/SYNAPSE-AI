import streamlit as st

from concurrent.futures import ThreadPoolExecutor

from backend.gemini import get_gemini_response
from backend.openai_client import get_openai_response
from backend.consensus import generate_consensus


# Page Configuration
st.set_page_config(
    page_title="SYNAPSE AI",
    page_icon="🧠",
    layout="wide"
)

# Application Heading
st.title("🧠 SYNAPSE AI")

st.subheader(
    "One Question. Multiple AI Minds. One Intelligent Answer."
)

st.write(
    "Ask a question and compare answers from multiple AI models."
)

st.divider()

# User Input
question = st.text_area(
    "Enter your question:",
    placeholder="Ask anything...",
    height=120
)

# Generate Button
if st.button("🚀 Generate Intelligence"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        # Generate responses simultaneously
        with st.spinner("Connecting AI models..."):

            with ThreadPoolExecutor(max_workers=2) as executor:

                gemini_future = executor.submit(
                    get_gemini_response, question
                )

                openai_future = executor.submit(
                    get_openai_response, question
                )

                gemini_answer = gemini_future.result()
                openai_answer = openai_future.result()

        # Display responses
        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("💎 Gemini Response")
            st.write(gemini_answer)

        with col2:

            st.subheader("🤖 OpenAI Response")
            st.write(openai_answer)

        # Generate Consensus
        st.divider()

        st.subheader("🧠 SYNAPSE Consensus Engine")

        with st.spinner("Analyzing both AI responses..."):

            final_answer = generate_consensus(
                question,
                gemini_answer,
                openai_answer
            )

        st.success("Analysis Completed!")

        st.markdown(final_answer)