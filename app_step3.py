import pandas as pd
import streamlit as st

st.set_page_config(page_title="Моя звичка", layout="wide")
st.title("Скільки коштує моя звичка")
st.write("Це перший застосунок на Streamlit.")

uploaded = st.sidebar.file_uploader("Свій CSV зі звичками", type="csv")
if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv("data/habits.csv")
    st.info("Файл не завантажено, показано приклад data/habits.csv")

REQUIRED = ["назва", "ціна_грн"]
missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    st.error("Немає колонок: " + ", ".join(missing))
    st.stop()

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
