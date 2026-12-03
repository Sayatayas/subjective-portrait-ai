
import streamlit as st

from modules.portrait import (
    create_portrait_description,
    create_ai_prompt
)

from modules.generator import generate_portrait


def show_constructor():

    st.title("Конструктор субъективного портрета")

    st.caption(
        "Ручное формирование внешности по отдельным "
        "визуальным признакам"
    )

    st.info(
        "Выбирайте только те характеристики, которые "
        "известны или необходимы для демонстрационного образца."
    )

    st.header("1. Общие характеристики")

    gender = st.selectbox(
        "Пол",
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
        "Рост",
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

    st.header("2. Форма лица")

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
            "Сердцевидное"
        ]
    )

    face_width = st.selectbox(
        "Ширина лица",
        ["Не запомнил", "Узкое", "Среднее", "Широкое"]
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
            "С выраженной складкой верхнего века"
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
            "Очень тёмные",
            "Голубые",
            "Серые",
            "Зелёные",
            "Другой"
        ]
    )

    eyebrows = st.selectbox(
        "Брови",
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
            "Нижняя губа тоньше верхней"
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

    st.header("6. Дополнительные признаки")

    ears = st.selectbox(
        "Уши",
        [
            "Не запомнил",
            "Небольшие",
            "Средние",
            "Крупные",
            "Оттопыренные",
            "Сросшаяся мочка"
        ]
    )

    special_features = st.text_area(
        "Особые приметы",
        placeholder="Шрамы, родинки, татуировки..."
    )

    clothing = st.text_area(
        "Одежда и головной убор",
        placeholder="Описание одежды и головного убора..."
    )

    accessories = st.text_area(
        "Аксессуары",
        placeholder="Очки, серьги, цепочка..."
    )

    additional_information = st.text_area(
        "Другие особенности",
        placeholder="Дополнительные сведения..."
    )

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
            "Дополнительные сведения": additional_information
        }

        st.session_state["constructor_data"] = portrait_data

        st.session_state["constructor_description"] = (
            create_portrait_description(portrait_data)
        )

        st.session_state["constructor_prompt"] = (
            create_ai_prompt(portrait_data)
        )

        st.session_state.pop("constructor_image", None)
        st.session_state.pop("constructor_seed", None)

    if "constructor_data" in st.session_state:

        st.success("Описание конструктора сформировано!")

        st.subheader("Описание внешности")

        st.text_area(
            "Результат",
            value=st.session_state["constructor_description"],
            height=250
        )

        with st.expander("Посмотреть задание для ИИ"):

            st.text_area(
                "Промпт",
                value=st.session_state["constructor_prompt"],
                height=350
            )

        st.subheader("Создание портрета")

        st.warning(
            "Используйте только вымышленные демонстрационные данные. "
            "Изображение не является средством установления личности."
        )

        if st.button(
            "Создать портрет",
            use_container_width=True
        ):

            try:

                with st.spinner("Генерация портрета..."):

                    image_result, seed = generate_portrait(
                        st.session_state["constructor_prompt"]
                    )

                    st.session_state["constructor_image"] = image_result
                    st.session_state["constructor_seed"] = seed

            except Exception as error:

                st.error(f"Ошибка генерации: {error}")

        if "constructor_image" in st.session_state:

            image_result = st.session_state["constructor_image"]

            if isinstance(image_result, dict):

                image_source = (
                    image_result.get("path")
                    or image_result.get("url")
                )

            elif isinstance(image_result, str):

                image_source = image_result

            else:

                image_source = None

            if image_source:

                st.subheader("Сгенерированный портрет")

                st.image(image_source, width=500)

                st.caption(
                    f"Seed генерации: "
                    f"{st.session_state['constructor_seed']}"
                )

            else:

                st.error("Не удалось получить изображение.")
