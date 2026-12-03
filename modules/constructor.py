
import streamlit as st
import streamlit.components.v1 as components

from modules.portrait import (
    create_portrait_description,
    create_ai_prompt
)

from modules.generator import generate_portrait


def render_face_preview(
    face_shape,
    hair_length,
    eye_shape,
    nose_shape,
    nose_tip,
    lips,
    hair_color
):
    """Создаёт схематическое изображение лица."""

    face_paths = {
        "Овальное": (
            "M150 65 C90 65 65 115 70 185 "
            "C75 260 105 305 150 310 "
            "C195 305 225 260 230 185 "
            "C235 115 210 65 150 65 Z"
        ),
        "Круглое": (
            "M150 65 C75 65 60 120 65 185 "
            "C70 255 105 305 150 305 "
            "C195 305 230 255 235 185 "
            "C240 120 225 65 150 65 Z"
        ),
        "Квадратное": (
            "M90 70 Q150 50 210 70 "
            "L225 235 Q210 300 150 310 "
            "Q90 300 75 235 Z"
        ),
        "Продолговатое": (
            "M150 45 C95 45 80 105 85 190 "
            "C90 275 115 325 150 330 "
            "C185 325 210 275 215 190 "
            "C220 105 205 45 150 45 Z"
        ),
        "Прямоугольное": (
            "M95 65 Q150 45 205 65 "
            "L220 245 Q200 310 150 315 "
            "Q100 310 80 245 Z"
        ),
        "Треугольное": (
            "M150 65 Q220 65 225 170 "
            "Q225 260 150 315 "
            "Q75 260 75 170 Q80 65 150 65 Z"
        ),
        "Ромбовидное": (
            "M150 50 Q205 80 225 170 "
            "Q205 265 150 310 "
            "Q95 265 75 170 Q95 80 150 50 Z"
        ),
        "Сердцевидное": (
            "M150 65 Q220 40 230 135 "
            "Q235 245 150 310 "
            "Q65 245 70 135 Q80 40 150 65 Z"
        )
    }

    face_path = face_paths.get(
        face_shape,
        face_paths["Овальное"]
    )

    # Цвет волос

    hair_colors = {
        "Чёрные": "#302824",
        "Тёмно-каштановые": "#493027",
        "Каштановые": "#70452F",
        "Русые": "#92704D",
        "Светлые": "#D5B77C",
        "Рыжие": "#A64F25",
        "Седые": "#B7B7B7"
    }

    hair_fill = hair_colors.get(
        hair_color,
        "#40332F"
    )

    # Длина волос

    if hair_length == "Лысый / без волос":
        hair_path = ""

    elif hair_length == "Длинные":
        hair_path = (
            "M72 175 Q55 35 150 35 Q245 35 228 175 "
            "L235 300 L215 300 L210 115 "
            "Q150 55 90 115 L85 300 L65 300 Z"
        )

    elif hair_length == "Средние":
        hair_path = (
            "M72 170 Q55 35 150 35 Q245 35 228 170 "
            "L220 225 L205 125 Q150 55 95 125 L80 225 Z"
        )

    elif hair_length == "Очень короткие":
        hair_path = (
            "M72 145 Q55 35 150 35 Q245 35 228 145 "
            "L210 110 Q150 55 90 110 Z"
        )

    else:
        hair_path = (
            "M72 145 Q55 35 150 35 Q245 35 228 145 "
            "L210 110 Q150 55 90 110 Z"
        )

    # Форма глаз

    if eye_shape == "Округлые":
        eye_element = """
        <ellipse cx="112" cy="165" rx="14" ry="11"
        fill="white" stroke="#333" stroke-width="2"/>
        <ellipse cx="188" cy="165" rx="14" ry="11"
        fill="white" stroke="#333" stroke-width="2"/>
        """

    elif eye_shape == "Узкие":
        eye_element = """
        <path d="M95 165 Q112 153 129 165 Q112 173 95 165"
        fill="white" stroke="#333" stroke-width="2"/>
        <path d="M171 165 Q188 153 205 165 Q188 173 171 165"
        fill="white" stroke="#333" stroke-width="2"/>
        """

    else:
        eye_element = """
        <path d="M95 165 Q112 150 129 165"
        fill="none" stroke="#333" stroke-width="3"/>
        <path d="M171 165 Q188 150 205 165"
        fill="none" stroke="#333" stroke-width="3"/>
        """

    # Форма носа

    if nose_shape == "Курносый" or nose_tip == "Приподнятый":
        nose_element = """
        <path d="M150 165 Q143 195 139 207
        Q150 214 162 204"
        fill="none" stroke="#8B5E52" stroke-width="3"/>
        """

    elif nose_shape == "С горбинкой":
        nose_element = """
        <path d="M150 165 Q140 185 154 195
        Q165 201 150 212"
        fill="none" stroke="#8B5E52" stroke-width="3"/>
        """

    elif nose_shape == "Широкий":
        nose_element = """
        <path d="M150 165 Q135 195 128 208
        Q150 220 172 208"
        fill="none" stroke="#8B5E52" stroke-width="4"/>
        """

    else:
        nose_element = """
        <path d="M150 165 L145 205 Q150 211 160 207"
        fill="none" stroke="#8B5E52" stroke-width="3"/>
        """

    # Форма губ

    if lips in ["Полные", "Очень полные"]:
        mouth_element = """
        <path d="M120 245 Q135 230 150 240
        Q165 230 180 245 Q150 270 120 245 Z"
        fill="#B96F70" stroke="#85494C" stroke-width="2"/>
        """

    elif lips in ["Тонкие", "Очень тонкие"]:
        mouth_element = """
        <path d="M125 248 Q150 242 175 248"
        fill="none" stroke="#85494C" stroke-width="2"/>
        """

    else:
        mouth_element = """
        <path d="M125 246 Q150 237 175 246
        Q150 260 125 246 Z"
        fill="#B96F70" stroke="#85494C" stroke-width="2"/>
        """

    # Собираем изображение

    svg = f"""
    <svg viewBox="0 0 300 370"
         width="100%"
         xmlns="http://www.w3.org/2000/svg">

        <rect width="300" height="370"
              rx="18" fill="#F0F0F0"/>

        <path d="M70 370 Q75 315 150 315
                 Q225 315 230 370"
              fill="#7D8792"/>

        <path d="{face_path}"
              fill="#D9A985"
              stroke="#805F50"
              stroke-width="2"/>

        <path d="{hair_path}"
              fill="{hair_fill}"
              stroke="{hair_fill}"
              stroke-width="2"/>

        <path d="M92 145 Q112 132 132 145"
              fill="none" stroke="#40332F"
              stroke-width="5"/>

        <path d="M168 145 Q188 132 208 145"
              fill="none" stroke="#40332F"
              stroke-width="5"/>

        {eye_element}

        <circle cx="112" cy="165" r="3" fill="#333"/>
        <circle cx="188" cy="165" r="3" fill="#333"/>

        {nose_element}

        {mouth_element}

        <path d="M72 175 Q55 180 78 210"
              fill="none" stroke="#805F50"
              stroke-width="3"/>

        <path d="M228 175 Q245 180 222 210"
              fill="none" stroke="#805F50"
              stroke-width="3"/>

    </svg>
    """

    components.html(
        svg,
        height=390,
        scrolling=False
    )


def show_constructor():

    st.title("Конструктор субъективного портрета")

    st.caption(
        "Визуальное моделирование внешности "
        "с возможностью последующей генерации изображения."
    )

    st.info(
        "Изменяйте характеристики и наблюдайте "
        "за схематическим предварительным просмотром."
    )

    controls, preview = st.columns([1.5, 1])

    with controls:

        st.subheader("Настройки внешности")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Лицо",
            "Глаза",
            "Нос и рот",
            "Волосы"
        ])

        with tab1:

            gender = st.selectbox(
                "Пол",
                ["Мужской", "Женский", "Не установлен"],
                key="constructor_gender"
            )

            age = st.selectbox(
                "Возраст",
                [
                    "Не установлен",
                    "До 18 лет",
                    "18–25 лет",
                    "26–35 лет",
                    "36–45 лет",
                    "46–55 лет",
                    "56–65 лет",
                    "Старше 65 лет"
                ],
                key="constructor_age"
            )

            face_shape = st.selectbox(
                "Форма лица",
                [
                    "Овальное",
                    "Круглое",
                    "Квадратное",
                    "Продолговатое",
                    "Прямоугольное",
                    "Треугольное",
                    "Ромбовидное",
                    "Сердцевидное"
                ],
                key="constructor_face_shape"
            )

            face_width = st.selectbox(
                "Ширина лица",
                ["Узкое", "Среднее", "Широкое"],
                key="constructor_face_width"
            )

            cheekbones = st.selectbox(
                "Скулы",
                [
                    "Незаметные",
                    "Умеренно выраженные",
                    "Выраженные",
                    "Широкие"
                ],
                key="constructor_cheekbones"
            )

            chin = st.selectbox(
                "Подбородок",
                [
                    "Маленький",
                    "Средний",
                    "Крупный",
                    "Округлый",
                    "Заострённый",
                    "Выступающий"
                ],
                key="constructor_chin"
            )

        with tab2:

            eye_shape = st.selectbox(
                "Форма глаз",
                [
                    "Овальные",
                    "Округлые",
                    "Миндалевидные",
                    "Узкие",
                    "С нависающим верхним веком"
                ],
                key="constructor_eye_shape"
            )

            eye_position = st.selectbox(
                "Расположение глаз",
                [
                    "Близко посаженные",
                    "Среднее расстояние",
                    "Широко посаженные"
                ],
                key="constructor_eye_position"
            )

            eye_color = st.selectbox(
                "Цвет глаз",
                [
                    "Карие",
                    "Светло-карие",
                    "Очень тёмные",
                    "Голубые",
                    "Серые",
                    "Зелёные",
                    "Другой"
                ],
                key="constructor_eye_color"
            )

            eyebrows = st.selectbox(
                "Брови",
                [
                    "Прямые",
                    "Дугообразные",
                    "Изогнутые",
                    "Широкие",
                    "Тонкие",
                    "Густые"
                ],
                key="constructor_eyebrows"
            )

        with tab3:

            nose_shape = st.selectbox(
                "Форма носа",
                [
                    "Прямой",
                    "С горбинкой",
                    "Курносый",
                    "Широкий",
                    "Узкий",
                    "Крупный",
                    "Небольшой"
                ],
                key="constructor_nose_shape"
            )

            nose_tip = st.selectbox(
                "Особенности кончика носа",
                [
                    "Округлый",
                    "Заострённый",
                    "Приподнятый",
                    "Опущенный",
                    "Широкий"
                ],
                key="constructor_nose_tip"
            )

            lips = st.selectbox(
                "Губы",
                [
                    "Средней полноты",
                    "Очень тонкие",
                    "Тонкие",
                    "Полные",
                    "Очень полные",
                    "Верхняя губа тоньше нижней",
                    "Нижняя губа тоньше верхней"
                ],
                key="constructor_lips"
            )

            mouth = st.selectbox(
                "Ширина рта",
                [
                    "Узкий",
                    "Средний",
                    "Широкий",
                    "Очень широкий"
                ],
                key="constructor_mouth"
            )

        with tab4:

            hair_color = st.selectbox(
                "Цвет волос",
                [
                    "Чёрные",
                    "Тёмно-каштановые",
                    "Каштановые",
                    "Русые",
                    "Светлые",
                    "Рыжие",
                    "Седые"
                ],
                key="constructor_hair_color"
            )

            hair_length = st.selectbox(
                "Длина волос",
                [
                    "Лысый / без волос",
                    "Очень короткие",
                    "Короткие",
                    "Средние",
                    "Длинные"
                ],
                key="constructor_hair_length"
            )

            hairstyle = st.selectbox(
                "Причёска",
                [
                    "Прямые волосы",
                    "Волнистые",
                    "Кудрявые",
                    "Зачёсанные назад",
                    "Пробор"
                ],
                key="constructor_hairstyle"
            )

            facial_hair = st.selectbox(
                "Растительность на лице",
                [
                    "Отсутствует",
                    "Усы",
                    "Короткая борода",
                    "Полная борода",
                    "Щетина",
                    "Усы и борода"
                ],
                key="constructor_facial_hair"
            )

    with preview:

        st.subheader("Предварительный просмотр")

        render_face_preview(
            face_shape,
            hair_length,
            eye_shape,
            nose_shape,
            nose_tip,
            lips,
            hair_color
        )

        st.caption(
            "Схематическая иллюстрация. "
            "Она не является точной копией будущего портрета."
        )

        st.markdown("**Выбранные характеристики**")

        st.write(f"Форма лица: {face_shape}")
        st.write(f"Глаза: {eye_shape}")
        st.write(f"Нос: {nose_shape}")
        st.write(f"Кончик носа: {nose_tip}")
        st.write(f"Волосы: {hair_length}")
        st.write(f"Цвет волос: {hair_color}")

    st.divider()

    st.subheader("Дополнительные характеристики")

    extra_col1, extra_col2 = st.columns(2)

    with extra_col1:

        ears = st.selectbox(
            "Уши",
            [
                "Не запомнил",
                "Небольшие",
                "Средние",
                "Крупные",
                "Оттопыренные",
                "Сросшаяся мочка"
            ],
            key="constructor_ears"
        )

        special_features = st.text_area(
            "Особые приметы",
            key="constructor_special_features"
        )

    with extra_col2:

        clothing = st.text_area(
            "Одежда и головной убор",
            key="constructor_clothing"
        )

        accessories = st.text_area(
            "Аксессуары",
            key="constructor_accessories"
        )

    additional_information = st.text_area(
        "Дополнительные сведения",
        key="constructor_additional"
    )

    portrait_data = {
        "Пол": gender,
        "Возраст": age,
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

    st.divider()

    st.subheader("Формирование портрета")

    if st.button(
        "Сформировать описание",
        use_container_width=True
    ):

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

        st.success("Описание сформировано")

        st.text_area(
            "Описание внешности",
            value=st.session_state["constructor_description"],
            height=250
        )

        if st.button(
            "Создать портрет",
            use_container_width=True
        ):

            try:

                with st.spinner("ИИ создаёт портрет..."):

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
