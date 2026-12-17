#streamlit based OCR app

from openai import OpenAI
import base64
import os
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
st.set_page_config(page_title="🍃Plant Disease Detection",layout="centered")
st.title("🌿 Dr. Leaf")
st.header("🤖Your AI-powered digital botanist for rapid disease diagnosis.")
file1=st.file_uploader("Upload an image file",type=["png"])
if file1 is not None:
    st.image(file1, caption="Uploaded Image")
    image_bytes=file1.read() #streamlit image upload
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")
    prompt = """
You are a plant disease detection expert with 10+ years of experience. Retrieve complete text from the image.
Mention the following details:
🌾PLANT DETAILS:[Give data in form of table]
Plant Species:
Variety:
Growth Stage:
Plant Environment:[Mention the conditions which are suitable for the plant to grow the best]
🍃VISUAL CONTEXT:[Give data in form of table]
Affected Parts:
Visual Symptoms:
Progression & Onset:
Disease:
☀️REMEDIES:[Give data in form of table]
Based on the disease provide the remedies point wise


"""
    if st.button("Analyze📝"):
        response = client.responses.create(
    model="gpt-4.1-mini",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": prompt
                },
                {
                    "type": "input_image",
                    "image_url": f"data:image/png;base64,{image_base64}"
                }
            ]
        }
    ]
)

        st.write(response.output_text)