import streamlit as st

st.title("Ganesh's First Dashboard")

name = st.text_input("Enter Student Name")

marks = st.number_input("Enter Marks", min_value=0, max_value=100)

st.write("Student Name:", name)
st.write("Marks:", marks)

if marks >= 40:
  st.write("Pass")
else:
  st.write("Fail")

st.write("Thank You!")
  
