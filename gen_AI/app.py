# open source api to create beautiful ui.
import streamlit as st
import pandas as pd
import numpy as np

## Title of the aplication
st.title("Hello Samarth")

## Display a simple text
st.write("this is a simple text")

## creating the DataFrame
df = pd.DataFrame({
    'index_value':[1,2,3,4],
    'second_column':[10,20,30,40]
})

## Display the DataFrame
st.write("Here is the DataFrame ")
st.write(df)

## create a line chart
chart_data = pd.DataFrame(
    np.random.randn(20,4),columns=['a', 'b', 'c', 'd']
)
st.write("Random 4 value comparision")
st.line_chart(chart_data)
st.write("Our DataFrame chart")
st.line_chart(df)