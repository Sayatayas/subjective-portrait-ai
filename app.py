
import streamlit as st

from modules.questionnaire import show_questionnaire
from modules.constructor import show_constructor
from modules.face_3d import show_3d_constructor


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


page = st.session_state.get("page", "home")


# Возврат на главную страницу
def back_home():
    st.session_state["page"] = "home"
    st.rerun()


# Страница опроса очевидца
if page == "questionnaire":

    if st.button("← Вернуться на главную"):
        back_home()

    show_questionnaire()


# Старый конструктор портрета
elif page == "constructor":

    if st.button("← Вернуться на главную"):
        back_home()

    show_constructor()


# Новый 3D-конструктор
elif page == "constructor_3d":

    if st.button("← Вернуться на главную"):
        back_home()

    show_3d_constructor()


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

    col1, col2, col3 = st.columns(3)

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

        st.markdown("### 2. Старый конструктор")

        st.write(
            "Первоначальная генерация портрета "
            "и ручная корректировка изображения."
        )

        if st.button(
            "Открыть старый конструктор",
            use_container_width=True
        ):

            st.session_state["page"] = "constructor"
            st.rerun()

    with col3:

        st.markdown("### 3. Новый 3D-конструктор")

        st.write(
            "Интерактивная модель головы, вращение "
            "и изменение отдельных черт лица."
        )

        if st.button(
            "Открыть 3D-конструктор",
            type="primary",
            use_container_width=True
        ):

            st.session_state["page"] = "constructor_3d"
            st.rerun()

    st.divider()

    st.header("Информация о системе")

    st.write("Название: Субъективный портрет")
    st.write("Версия: 0.4")
    st.write("Назначение: демонстрационный прототип")

    st.caption(
        "Академия правоохранительных органов "
        "при Генеральной прокуратуре Республики Казахстан"
    )
