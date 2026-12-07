import pandas as pd
import streamlit as st

st.set_page_config(page_title="Моя звичка", layout="wide")
st.title("Скільки коштує моя звичка")
st.write("Це перший застосунок на Streamlit.")

df = pd.read_csv("data/habits.csv")

st.sidebar.header("Моя звичка")
habit = st.sidebar.selectbox("Звичка", df["назва"])
times = st.sidebar.slider("Разів на тиждень", 0, 14, 7)

row = df[df["назва"] == habit]
price = int(row["ціна_грн"].iloc[0])
year = price * times * 52
c1, c2, c3 = st.columns(3)
c1.metric("За тиждень, грн", price * times)
c2.metric("За місяць, грн", round(year / 12))
c3.metric("За рік, грн", year)

st.dataframe(df)
st.bar_chart(df, x="назва", y="ціна_грн")
