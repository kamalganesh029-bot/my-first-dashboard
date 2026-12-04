import streamlit as st

st.title("Ganesh's First Dashboard")

name = st.text_input("Enter Student Name")

f_name = st.text_input("Enter Father's Name")

m_name = st.text_input("Enter Mother's Name")

marks = st.number_input("Enter Marks", min_value=0, max_value=100)

st.write("Student Name:", name)
st.write("Father's Name:", f_name)
st.write("Mother's Name:", m_name)         
st.write("Marks:", marks)

  
if marks >= 40:
  st.write("Pass")
elif marks <= 0:
  st.write("Invalid Marks!")
else:
  st.write("Fail")

st.write("Thank You!", name)
  
