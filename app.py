import streamlit as st
from chatbot import get_ans

st.set_page_config(page_title="Youtube RAG Chatbot")
st.title("YouTube RAG Chatbot")
st.write("Ask question based on youtube video")

#input for video id
video_id = st.text_input("Inter Youtube video id")

#input for question
question = st.text_input("Ask a question about the video:")

if st.button("Get Answer"):
    if video_id and question:
        with st.spinner("Processing"):
            try:
                answer = get_ans(video_id,question)
                st.success("Answer")
                st.write(answer)
            except Exception as e:
                st.error(f"an error occurred: {e}")
    else:
        st.warning('please enter both video id and question')
