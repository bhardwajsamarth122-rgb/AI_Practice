import streamlit as st
import pandas as pd

st.title("Streamlit Text Input")

name = st.text_input("Enter your name : ")
if name:
    st.write(f"hello, {name}")
    
data = {
    "Name" : ["john" , "Jane", "Jake", "Jill"],
    "Age" : [28, 24, 35, 40],
    "City" : ["New York", "Los Angles", "Chicago", "Houston"],
}

df = pd.DataFrame(data)
df.tocsv("S")
st.write(df)