import streamlit as st
import urllib.parse 

st.title("✨ AI Sticker Generator")
st.write("Enter a description to generate a real sticker image.")

#User Input
user_prompt = st.text_input("Describe your sticker:", "A grumpy cat saying Monday Again")

if st.button("Generate Image"):
    if user_prompt:
        enhanced_prompt = f"die-cut vinyl sticker, white border, vector style, high quality, {user_prompt}"
        clean_prompt = urllib.parse.quote(enhanced_prompt)
        #Pollinations.ai (free API) to generate the image
        image_url = f"https://image.pollinations.ai/prompt/{clean_prompt}?nologo=true"
        st.subheader("Your Sticker:")
        st.image(image_url, caption=user_prompt)
    else:
        st.warning("Please enter a text prompt first!")