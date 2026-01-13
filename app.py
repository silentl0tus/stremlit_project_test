import streamlit as st



st.title("Калькулятор")

val1 = st.number_input("Insert a number", key = "val1")
val2 = st.number_input("Insert a number", key = "val2")

st.write (f"Результат {val1 +val2}")
