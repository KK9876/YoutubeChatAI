import streamlit as st
import youtube_chat_backend as backend

st.title("YouTube Video Chat")

video_url = st.text_input("Enter YouTube URL")
question = st.text_input("Ask Question")

def extract_video_id(url):
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    return url

if st.button("Ask"):

    if video_url and question:
        video_id = extract_video_id(video_url)

        with st.spinner("Processing transcript + AI..."):
            answer = backend.ask_youtube(video_id, question)

        st.success("Answer:")
        st.write(answer)
    else:
        st.warning("Enter URL and Question")
