
import streamlit as st

from modules.portrait import (
    create_portrait_description,
    create_ai_prompt
)

from modules.generator import generate_portrait


def show_questionnaire():

    st.title("Опрос очевидца")

    st.caption(
        "Сбор сведений для подготовки субъективного портрета"
    )

    st.info(
        "Указывайте только те признаки, которые очевидец "
        "действительно запомнил. Если признак неизвестен, "
        "выберите «Не запомнил»."
    )

    # 1. Общие сведения

    st.header("1. Общие сведения")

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
            "56–65 лет",
            "Старше 65 лет"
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

    body = st.selectbox(
        "Телосложение",
        [
            "Не запомнил",
            "Худощавое",
            "Среднее",
            "Плотное",
            "Полное",
            "Атлетическое"
        ]
    )

    # 2. Общие особенности лица

    st.header("2. Общие особенности лица")

    face_shape = st.selectbox(
        "Форма лица",
        [
            "Не запомнил",
            "Очень круглое",
            "Круглое",
            "Овально-круглое",
            "Овальное",
            "Удлинённо-овальное",
            "Продолговатое",
            "Прямоугольное",
            "Квадратное",
            "Треугольное",
            "Ромбовидное",
            "Сердцевидное",
            "Другое"
        ]
    )

    face_width = st.selectbox(
        "Ширина лица",
        [
            "Не запомнил",
            "Узкое",
            "Среднее",
            "Широкое"
        ]
    )

    cheekbones = st.selectbox(
        "Скулы",
        [
            "Не запомнил",
            "Незаметные",
            "Умеренно выраженные",
            "Выраженные",
            "Широкие"
        ]
    )

    chin = st.selectbox(
        "Подбородок",
        [
            "Не запомнил",
            "Маленький",
            "Средний",
            "Крупный",
            "Округлый",
            "Заострённый",
            "Выступающий"
        ]
    )

    # 3. Глаза и брови

    st.header("3. Глаза и брови")

    eye_shape = st.selectbox(
        "Форма глаз",
        [
            "Не запомнил",
            "Округлые",
            "Овальные",
            "Миндалевидные",
            "Узкие",
            "С нависающим верхним веком",
            "С выраженной складкой верхнего века",
            "Другая особенность"
        ]
    )

    eye_position = st.selectbox(
        "Расположение глаз",
        [
            "Не запомнил",
            "Близко посаженные",
            "Среднее расстояние",
            "Широко посаженные"
        ]
    )

    eye_color = st.selectbox(
        "Цвет глаз",
        [
            "Не запомнил",
            "Карие",
            "Светло-карие",
            "Чёрные (очень тёмные)",
            "Голубые",
            "Серые",
            "Зелёные",
            "Другой"
        ]
    )

    eyebrows = st.selectbox(
        "Форма бровей",
        [
            "Не запомнил",
            "Прямые",
            "Дугообразные",
            "Изогнутые",
            "Широкие",
            "Тонкие",
            "Густые"
        ]
    )

    # 4. Нос и рот

    st.header("4. Нос и рот")

    nose_shape = st.selectbox(
        "Форма носа",
        [
            "Не запомнил",
            "Прямой",
            "С горбинкой",
            "Курносый",
            "Широкий",
            "Узкий",
            "Крупный",
            "Небольшой"
        ]
    )

    nose_tip = st.selectbox(
        "Особенности кончика носа",
        [
            "Не запомнил",
            "Округлый",
            "Заострённый",
            "Приподнятый",
            "Опущенный",
            "Широкий"
        ]
    )

    lips = st.selectbox(
        "Губы",
        [
            "Не запомнил",
            "Очень тонкие",
            "Тонкие",
            "Средней полноты",
            "Полные",
            "Очень полные",
            "Верхняя губа тоньше нижней",
            "Нижняя губа тоньше верхней",
            "Верхняя губа полнее нижней",
            "Нижняя губа полнее верхней"
        ]
    )

    mouth = st.selectbox(
        "Ширина рта",
        [
            "Не запомнил",
            "Очень узкий",
            "Узкий",
            "Немного уже среднего",
            "Средний",
            "Немного шире среднего",
            "Широкий",
            "Очень широкий"
        ]
    )

    # 5. Волосы и растительность на лице

    st.header("5. Волосы и растительность на лице")

    hair_color = st.selectbox(
        "Цвет волос",
        [
            "Не запомнил",
            "Чёрные",
            "Тёмно-каштановые",
            "Каштановые",
            "Русые",
            "Светлые",
            "Рыжие",
            "Седые",
            "Окрашенные"
        ]
    )

    hair_length = st.selectbox(
        "Длина волос",
        [
            "Не запомнил",
            "Лысый / без волос",
            "Очень короткие",
            "Короткие",
            "Средние",
            "Длинные"
        ]
    )

    hairstyle = st.selectbox(
        "Причёска",
        [
            "Не запомнил",
            "Прямые волосы",
            "Волнистые",
            "Кудрявые",
            "Зачёсанные назад",
            "Пробор",
            "Другая"
        ]
    )

    facial_hair = st.selectbox(
        "Растительность на лице",
        [
            "Не запомнил",
            "Отсутствует",
            "Усы",
            "Короткая борода",
            "Полная борода",
            "Щетина",
            "Усы и борода"
        ]
    )

    # 6. Уши и особые приметы

    st.header("6. Уши и особые приметы")

    ears = st.selectbox(
        "Особенности ушей",
        [
            "Не запомнил",
            "Небольшие",
            "Средние",
            "Крупные",
            "Оттопыренные",
            "Сросшаяся мочка",
            "Другая особенность"
        ]
    )

    special_features = st.text_area(
        "Шрамы, родинки, татуировки и другие особые приметы",
        placeholder="Опишите расположение, размер и особенности..."
    )

    # 7. Одежда и дополнительные сведения

    st.header("7. Одежда и дополнительные сведения")

    clothing = st.text_area(
        "Одежда и головной убор",
        placeholder="Например: тёмная куртка, кепка..."
    )

    accessories = st.text_area(
        "Аксессуары",
        placeholder="Очки, серьги, цепочка и другие предметы..."
    )

    additional_information = st.text_area(
        "Другие запомнившиеся особенности",
        placeholder="Свободное описание очевидца..."
    )

    # 8. Надёжность воспоминаний

    st.header("8. Надёжность воспоминаний")

    memory_quality = st.selectbox(
        "Насколько хорошо очевидец запомнил внешность?",
        [
            "Хорошо запомнил",
            "Запомнил частично",
            "Запомнил плохо"
        ]
    )

    observation_conditions = st.text_area(
        "Условия наблюдения",
        placeholder="Расстояние, освещение, продолжительность наблюдения..."
    )

    # Формирование описания

    if st.button(
        "Сформировать описание",
        use_container_width=True
    ):

        portrait_data = {
            "Пол": gender,
            "Возраст": age,
            "Рост": height,
            "Телосложение": body,
            "Форма лица": face_shape,
            "Ширина лица": face_width,
            "Скулы": cheekbones,
            "Подбородок": chin,
            "Форма глаз": eye_shape,
            "Расположение глаз": eye_position,
            "Цвет глаз": eye_color,
            "Брови": eyebrows,
            "Форма носа": nose_shape,
            "Кончики носа": nose_tip,
            "Губы": lips,
            "Ширина рта": mouth,
            "Цвет волос": hair_color,
            "Длина волос": hair_length,
            "Причёска": hairstyle,
            "Растительность на лице": facial_hair,
            "Уши": ears,
            "Особые приметы": special_features,
            "Одежда": clothing,
            "Аксессуары": accessories,
            "Дополнительные сведения": additional_information,
            "Качество воспоминаний": memory_quality,
            "Условия наблюдения": observation_conditions
        }

        st.session_state["portrait_data"] = portrait_data

        st.session_state["description"] = (
            create_portrait_description(portrait_data)
        )

        st.session_state["ai_prompt"] = (
            create_ai_prompt(portrait_data)
        )

        st.session_state.pop("generated_image", None)
        st.session_state.pop("generated_seed", None)

    # Отображение сформированного описания

    if "portrait_data" in st.session_state:

        st.success("Описание сформировано!")

        st.subheader("Структурированное описание внешности")

        st.text_area(
            "Описание для дальнейшей работы",
            value=st.session_state["description"],
            height=300
        )

        with st.expander("Посмотреть задание для ИИ"):

            st.text_area(
                "Промпт для генерации портрета",
                value=st.session_state["ai_prompt"],
                height=350
            )

        st.subheader("Результат опроса")

        for key, value in st.session_state["portrait_data"].items():

            st.write(
                f"**{key}:** {value or 'Не указано'}"
            )

        st.divider()

        # Генерация изображения

        st.subheader("Генерация субъективного портрета")

        st.warning(
            "Используйте только вымышленные демонстрационные данные. "
            "Результат является ориентирующим изображением, "
            "а не средством установления личности."
        )

        if st.button(
            "Создать портрет",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "ИИ создаёт портрет. Подождите..."
                ):

                    image_result, seed = generate_portrait(
                        st.session_state["ai_prompt"]
                    )

                    st.session_state["generated_image"] = image_result
                    st.session_state["generated_seed"] = seed

            except Exception as error:

                st.error(
                    f"Ошибка генерации: {error}"
                )

        # Отображение результата

        if "generated_image" in st.session_state:

            image_result = st.session_state["generated_image"]

            if isinstance(image_result, dict):

                image_source = (
                    image_result.get("path")
                    or image_result.get("url")
                )

            elif isinstance(image_result, str):

                image_source = image_result

            else:

                image_source = None

                st.error(
                    f"Неизвестный формат изображения: "
                    f"{type(image_result).__name__}"
                )

            if image_source:

                st.subheader("Сгенерированный портрет")

                st.image(
                    image_source,
                    width=500
                )

                st.caption(
                    f"Seed генерации: "
                    f"{st.session_state['generated_seed']}"
                )

            else:

                st.error(
                    "Генератор не вернул файл изображения."
                )
