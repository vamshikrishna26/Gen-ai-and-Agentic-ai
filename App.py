#Create a simple Hello World Program using streamlit    
import streamlit as st
st.title("Hello World")
st.write("This is a simple Hello World Program using streamlit")

#Create a Button to print "Hello World"
if st.button("Click me"):
    st.write("Hello World")

#Create a Text input to print the text input
text_input = st.text_input("Enter your name")
st.write(f"Hello {text_input}")

#Create a Text area to print the text area
text_area = st.text_area("Enter your name")
st.write(f"Hello {text_area}")      

#Create a Selectbox to print the selectbox
selectbox = st.selectbox("Select your name", ["John", "Jane", "Jim", "Jill"])
st.write(f"Hello {selectbox}")

#Create a Radio button to print the radio button
radio_button = st.radio("Select your name", ["John", "Jane", "Jim", "Jill"])
st.write(f"Hello {radio_button}")

#Create a Checkbox to print the checkbox
checkbox = st.checkbox("Select your name", ["John", "Jane", "Jim", "Jill"])
st.write(f"Hello {checkbox}")