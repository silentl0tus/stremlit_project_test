import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# st.title("Загрузка данных")
uploaded_file = st.file_uploader(
    "Загрузите файл в формате csv",
    type =["csv"]
    )

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Данныe: ")
    st.dataframe(df)
    dfs = {
        "male": df[df["customer_gender"]=="male"],
        "female": df[df["customer_gender"]=="female"]
        }
    for title, data in dfs.items():
        data.drop(columns=["customer_gender"], inplace=True)
        st.subheader(f"Данные {title}:")
        st.dataframe(data)
# df1 = pd.DataFrame(pd.read_csv("data.csv"))
# df1.describe()
    fig, ax = plt.subplots()
    
    ax.hist(dfs["male"]["customer_age"])
    
    st.pyplot(fig)

    st.bar_chart(data = dfs["male"], x = "country", y = "customer_age")
    st.bar_chart(data = dfs["female"], x = "revenue", y = "customer_age")
    st.line_chart(data = dfs["female"][dfs["female"]["revenue"]>500], x = "customer_age", y = "revenue")


