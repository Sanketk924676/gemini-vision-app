from dotenv import load_dotenv
load_dotenv() #load environment variables from .env.


import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-1.5-flash')

##nfunction to load OpenAI model and get response
def get_gemini_response(input,image):
    if input != "":
        response = model.generate_content([input,image])
        parts = response.candidates[0].content.parts
        text = ' '.join(part.text for part in parts)

        return text
    
## Initialize streamlit app

st.set_page_config(page_title="Gemini Image Demo")
st.header("Gemini Computer Vision Application")
input=st.text_input("Input Prompt",key="input")
uploaded_file = st.file_uploader("Choose an image...",type=["jpg","jpeg","png","jfif"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image,caption="Uploaded Image.")

submit=st.button("Submit")
## if ask button is clicked
if  submit:
    response=get_gemini_response(input,image)
    st.subheader("The  Response is")
    st.write(response)