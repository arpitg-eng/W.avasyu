import streamlit as st

#Title of App
st.title ("My first streamlit App")
#Adding Text
st.write("nndjadjnsd")

#Text input
name=st.text_input("Enter your name :")
#Number input
age=st.number_input("Enter your age :")

#display a message when button is clicked
if st.button("Sumbit"):
    st.write("Hello,{name},!Welcome broski")