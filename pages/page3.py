import streamlit as st
from PIL import Image

image = Image.open('./data/player.png')
st.image(image, width=200)