import streamlit as st
from PIL import Image

st.title('ひよこアプリ')
st.caption('これはひよこの遊びで作ったテストアプリです')

image = Image.open('./data/player.png')
st.image(image, width=200)