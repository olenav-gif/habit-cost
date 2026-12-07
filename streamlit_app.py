import streamlit as st
import pandas as pd
from app.calculator import cost_per_month, cost_per_week, cost_per_year, dreams_i_can_afford
from app.config import DREAMS_FILE, HABITS_FILE
from app.data_loader import load_prices
from app.validation import validate




st.set_page_config(page_title="Моя звичка", layout="wide")
st.title("Скільки коштує моя звичка")
st.write("Це перший застосунок на Streamlit.")
#st.write("Це перша спроба щось змінити.")
uploaded = st.sidebar.file_uploader("Свій CSV зі звичками", type="csv")
if uploaded is not None:
    df = pd.read_csv(uploaded)
else:    
    df = pd.read_csv(HABITS_FILE)
    st.info("Файл не завантажено, показано приклад data/habits.csv")

problems = validate(df)
if problems:
    for p in problems:
        st.error(p)
    st.stop 



st.metric("Звичок у файлі", len(df))
st.sidebar.header("Моя звичка")
habit = st.sidebar.selectbox("Звичка", df["назва"])
times = st.sidebar.slider("Разів на тиждень", 0, 14, 7)
row = df[df["назва"] == habit]
price = int(row["ціна_грн"].iloc[0])
year = cost_per_year(price, times)
c1, c2, c3 = st.columns(3)
c1.metric("За тиждень, грн", cost_per_week(price, times))
c2.metric("За місяць, грн", cost_per_month(price, times))
c3.metric("За рік, грн", year)

st.subheader("За рік на ці гроші можна було б")
affordable = dreams_i_can_afford(load_prices(DREAMS_FILE), year)
if not affordable:
    st.warning("Поки грошей не вистачає на жодну мрію зі списку.")
for dream in affordable:
    st.success(dream)


st.dataframe(df)
st.bar_chart(df, x="назва", y="ціна_грн")
c1, c2 = st.columns(2)
c1.metric("Звичок", len(df))
c2.metric("Найдорожча, грн", int(df["ціна_грн"].max()))