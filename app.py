import streamlit as st
import os
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

# 環境変数を取得
greeting = os.getenv("GREETING", "Hello from default value!")

st.title("Simple Streamlit App")
st.write("This is a sample application bundled with PyInstaller.")

st.write(f"Message: {greeting}")

if st.button("Click me"):
    st.balloons()
