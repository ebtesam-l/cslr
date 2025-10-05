import streamlit as st
import cv2
import pytube
import matplotlib.pyplot as plt

st.title("Continuous Saudi Sign Language")

# Add a file uploader for the video in the sidebar
with st.sidebar:
    video_file = st.file_uploader("Upload Video (.mp4)")

# Add a file uploader for the annotation file in the sidebar
with st.sidebar:
    annotation_file = st.file_uploader("Upload Annotation File (.txt)")

# Process the video and annotation file
if video_file is not None and annotation_file is not None:
    # Download the video
    video_path = "/Users/ibtesam/Desktop/CSLR/13_0508.mp4"
    with open(video_path, "wb") as f:
        f.write(video_file.getbuffer())

    # Download the annotation file
    annotation_path = "/Users/ibtesam/Desktop/CSLR/annotation.txt"
    with open(annotation_path, "wb") as f:
        f.write(annotation_file.getbuffer())

    # Display the content of the annotation file in the sidebar
    #st.subheader("Annotation Content")
    with open(annotation_path, "r") as f:
        annotation_content = f.read()

    # Split the annotation content into headers and values
    headers = ["Gloss", "Arabic", "English"]
    values = annotation_content.split("\n")
    values_ = [values[1], values[3], values[5]]    


    # Display the video using Streamlit
    col1, col2 = st.columns([2, 1])  # Set the width ratio for the columns
    with col1:
        st.subheader("Video")
        st.video(video_path, width=320)

    with col2:
        #st.subheader("Annotation Content")
        # Display the headers and values in the sidebar
        for i, header in enumerate(headers):
           st.header(header)
           st.write(values_[i])
  

   

   