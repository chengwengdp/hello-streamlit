import streamlit as st

st.title("My First AI App")
name = st.text_input("Enter your name")

if st.button("Click Me"):
    st.write(f"Hello {name} 👋")
    st.markdown(f"## Hello {name}")

