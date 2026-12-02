
import streamlit as st


def show_questionnaire():
    st.title("Опрос очевидца")

    st.info(
        "Цель опроса — зафиксировать признаки внешности, "
        "которые очевидец самостоятельно запомнил."
    )

    st.subheader("1. Общие сведения")

    gender = st.selectbox(
        "Пол наблюдаемого лица",
        ["Не установлен", "Мужской", "Женский"]
    )

    age = st.selectbox(
        "Предполагаемый возраст",
        [
            "Не установлен",
            "До 18 лет",
            "18–25 лет",
            "26–35 лет",
            "36–45 лет",
            "46–55 лет",
            "Старше 55 лет"
        ]
    )

    height = st.selectbox(
        "Предполагаемый рост",
        [
            "Не установлен",
            "Низкий",
            "Ниже среднего",
            "Средний",
            "Выше среднего",
            "Высокий"
        ]
    )

    st.subheader("2. Особенности внешности")

    face_shape = st.selectbox(
        "Форма лица",
        [
            "Не запомнил",
            "Овальное",
            "Круглое",
            "Квадратное",
            "Продолговатое",
            "Треугольное"
        ]
    )

    hair_color = st.selectbox(
        "Цвет волос",
        [
            "Не запомнил",
            "Чёрные",
            "Тёмные",
            "Русые",
            "Светлые",
            "Рыжие",
            "Седые"
        ]
    )

    eye_color = st.selectbox(
        "Цвет глаз",
        [
            "Не запомнил",
            "Карие",
            "Голубые",
            "Серые",
            "Зелёные",
            "Не удалось определить"
        ]
    )

    st.subheader("3. Дополнительные признаки")

    special_features = st.text_area(
        "Особые приметы",
        placeholder="Например: шрам на левой щеке, родинка..."
    )

    additional_information = st.text_area(
        "Иные сведения, запомнившиеся очевидцу",
        placeholder="Укажите дополнительные особенности..."
    )

    if st.button("Сформировать описание", use_container_width=True):
        st.session_state["portrait_data"] = {
            "Пол": gender,
            "Возраст": age,
            "Рост": height,
            "Форма лица": face_shape,
            "Цвет волос": hair_color,
            "Цвет глаз": eye_color,
            "Особые приметы": special_features,
            "Дополнительные сведения": additional_information
        }

        st.success("Описание успешно сформировано!")

        st.subheader("Результат опроса")

        for key, value in st.session_state["portrait_data"].items():
            st.write(f"**{key}:** {value or 'Не указано'}")
