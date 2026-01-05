import streamlit as st
import requests

API_URL = "http://localhost:8000/summarize"

st.set_page_config(page_title="Video Summarizer", layout="wide")
st.title("Video Summarizer")

url = st.text_input("Enter the video URL:")

if st.button("Summarize"):
    if url:
        with st.spinner("Summarizing..."):
            response = requests.post(API_URL, json={"url": url})
            if response.status_code == 200:
                summary = response.json().get("summary", "")
                st.subheader("Summary:")
                st.write(summary)
            else:
                st.error("Error summarizing the video. Please try again.")
    else:
        st.warning("Please enter a valid video URL.")