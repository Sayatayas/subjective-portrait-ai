
import streamlit as st
from modules.questionnaire import show_questionnaire

st.set_page_config(
    page_title="Субъективный портрет",
    page_icon="👤",
    layout="wide"
)

hf_token = st.secrets.get("HF_TOKEN", "")

if hf_token:
    st.sidebar.success("Hugging Face: токен подключён")
else:
    st.sidebar.error("Hugging Face: токен не найден")
    
# Проверяем, открыт ли опрос
if st.session_state.get("page") == "questionnaire":
    if st.button("← Вернуться на главную"):
        st.session_state["page"] = "home"
        st.rerun()

    show_questionnaire()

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
            "Выбор формы лица, глаз, носа, бровей "
            "и других внешних признаков."
        )
        st.button(
            "Открыть конструктор",
            use_container_width=True
        )

    st.divider()

    st.header("Информация о системе")

    st.write("Название: Субъективный портрет")
    st.write("Версия: 0.2")
    st.write("Назначение: демонстрационный прототип")

    st.caption(
        "Академия правоохранительных органов "
        "при Генеральной прокуратуре Республики Казахстан"
    )
