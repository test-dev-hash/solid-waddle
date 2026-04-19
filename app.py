import streamlit as st
from api_calling import audio_transcription, note_generator, quiz_generator
from PIL import Image

st.title('Note Summary and Quiz Generator.')
st.markdown('Upload upto 3 images to generate Note summary and Quizzes')
st.divider()


with st.sidebar:
    st.markdown('Controls')

    images= st.file_uploader('Upload the photos of your note',type=['jpg','png','jpeg'], accept_multiple_files= True)

    pil_images =[]

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)


    if images:
  
        if len(images)>3:
            st.error('Upload at max 3 images.')
        else:


            st.subheader('Your Upload image:')
            col = st.columns(len(images))

          
            for i, img in enumerate(images):
               with col[i]:
                    st.image(img)


    # difficulty
    selected_option = st.selectbox(
        'Enter the difficulty level......',
        ('easy','medium','hard'),index = None
    )

    # if selected_option:
    #     st.markdown(f' you have selected **{selected_option}** as difficulty level.')
    # else:
    #     st.error("please select difficulty ")
    
    
    
    pressed= st.button('Click the button to initiate AI',type='primary')


if pressed:
    if not images:
        st.error('You must upload 1 image')
    if not selected_option:
        st.error('You must select a difficulty')

    if images and selected_option:
        #note
        with st.container(border=True):
            st.subheader('Your Note')

            # this will replaced by ai api call
            with st.spinner('Ai is writing note for you...'):
                note_generator = note_generator(pil_images) 
                st.markdown(note_generator)


        #audio transcript
        with st.container(border=True):
            st.subheader('Audio transcript')

            # clean note text
            text = note_generator

            # Remove headings
            text = text.replace("#", "")

            # Remove bold/italic
            text = text.replace("**", "").replace("*", "")

            # Replace bullet points with pauses
            text = text.replace("-", ". ")

            # Remove code blocks
            text = text.replace("```", "")

            # Replace new lines with pauses
            text = text.replace("\n", ". ")

            with st.spinner('Ai is generating audio  for you...'):
                audio_transcription = audio_transcription(text)
                st.audio(audio_transcription)


        #quiz
        with st.container(border=True):
            st.subheader(f'Quiz {selected_option} difficulty')

            with st.spinner('Ai is generating quizzes  for you...'):
                quizzes = quiz_generator(pil_images,selected_option)

                # this will replaced by ai api call 
                st.markdown(quizzes)















