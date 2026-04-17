import streamlit as st
from api_calling import audio_transcription, note_generator, quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 image to generate Note summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("upload Images")
    images = st.file_uploader("Upload the photos of your note",
                        type=["jpg", "jpeg", "png"],
                        accept_multiple_files = True
    )
    
    pil_images =[]
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images) >3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")

            col = st.columns(len(images))
            
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)


    #difficulty

    selected_option = st.selectbox(
        "Select the difficulty level for the quiz",
        ("Easy", "Medium", "Hard"),
        index=None
    )

    if selected_option:
        st.markdown(f"you selected **{selected_option}** as difficulty of your quiz")
    else:
        st.error("you must select a dificulty")

    pressed = st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("you must select a difficulty")

    if images and selected_option:
        
        #note

        with st.container(border=True):
            st.subheader("your Note")
            
            #the portion below will be replaced by API Call
            with st.spinner("Generating Notes..."):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #Audio transcipt
        with st.container(border=True):
            st.subheader("Audio Transcipt")
            
            #the portion below will be replaced by API Call
            with st.spinner("Generating Audio..."):
                #clearing the markdown

                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")

                audio_buffer = audio_transcription(generated_notes)
                st.audio(audio_buffer)

        #Quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) difficulty")
            
            #the portion below will be replaced by API Call
            with st.spinner("Generating Quiz..."):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)