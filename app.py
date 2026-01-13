import streamlit as st



st.title("Приветствие")

# val1 = st.number_input("Insert a number", key = "val1")
# val2 = st.number_input("Insert a number", key = "val2")

# st.write (f"Результат {val1 +val2}")

FIRST_NAME=st.text_input("name")
SECOND_NAME=st.text_input("second_name")

st.write (f"Привет, {FIRST_NAME} {SECOND_NAME}. Добро пожаловать на стримлит. МЫ очень удобный сервис, ты быстро всё освоишь")



if "show_text" not in st.session_state:
    st.session_state.show_text = False


if st.session_state.show_text:
    st.write("Спрятанное сообщение")


def show_handler():
    st.session_state.show_text = not st.session_state.show_text

st.button("Кликни, чтобы получить текст", on_click=show_handler())


