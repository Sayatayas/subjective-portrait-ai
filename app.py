
import streamlit as st
import cv2
import mediapipe as mp

from modules.questionnaire import show_questionnaire
from modules.constructor import show_constructor


st.set_page_config(
    page_title="Субъективный портрет",
    page_icon="👤",
    layout="wide"
)

# Проверка Hugging Face
hf_token = st.secrets.get("HF_TOKEN", "")

if hf_token:
    st.sidebar.success("Hugging Face: токен подключён")
else:
    st.sidebar.error("Hugging Face: токен не найден")

# Проверка библиотек для обработки лица
st.sidebar.divider()
st.sidebar.subheader("Проверка библиотек")

st.sidebar.success(f"OpenCV: {cv2.__version__}")
st.sidebar.success(f"MediaPipe: {mp.__version__}")

# Определяем текущую страницу
page = st.session_state.get("page", "home")


# Страница опроса очевидца
if page == "questionnaire":

    if st.button("← Вернуться на главную"):
        st.session_state["page"] = "home"
        st.rerun()

    show_questionnaire()


# Страница конструктора
elif page == "constructor":

    if st.button("← Вернуться на главную"):
        st.session_state["page"] = "home"
        st.rerun()

    show_constructor()


# Главная страница
else:

    st.title("👤 Субъективный портрет")

    st.subheader(
        "Интеллектуальная система составления "
        "субъективного портрета лица"
    )

    st.info(
        "Демонстрационная версия программного продукта "
        "для подготовки ориентирующего изображения."
    )

    st.warning(
        "Создаваемый портрет является ориентирующим "
        "материалом и не устанавливает личность человека."
    )

    st.header("Главное меню")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 1. Составление описания")

        st.write(
            "Структурированный опрос очевидца "
            "о запомнившихся особенностях внешности."
        )

        if st.button(
            "Перейти к опросу",
            use_container_width=True
        ):

            st.session_state["page"] = "questionnaire"
            st.rerun()

    with col2:

        st.markdown("### 2. Конструктор портрета")

        st.write(
            "Ручной выбор формы лица, глаз, носа, "
            "бровей, волос и других внешних признаков."
        )

        if st.button(
            "Открыть конструктор",
            use_container_width=True
        ):

            st.session_state["page"] = "constructor"
            st.rerun()

    st.divider()

    st.header("Информация о системе")

    st.write("Название: Субъективный портрет")
    st.write("Версия: 0.3")
    st.write("Назначение: демонстрационный прототип")

    st.caption(
        "Академия правоохранительных органов "
        "при Генеральной прокуратуре Республики Казахстан"
    )
