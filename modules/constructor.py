
import streamlit as st
from PIL import Image
from io import BytesIO

from modules.generator import generate_portrait
from modules.face_morph import morph_face


FEATURES = {
    "Форма лица": [
        "Не помню", "Овальное", "Круглое", "Квадратное",
        "Продолговатое", "Прямоугольное", "Треугольное",
        "Ромбовидное"
    ],
    "Ширина лица": [
        "Не помню", "Узкое", "Среднее", "Широкое"
    ],
    "Лоб": [
        "Не помню", "Низкий", "Средний", "Высокий",
        "Широкий", "Узкий"
    ],
    "Скулы": [
        "Не помню", "Слабо выраженные", "Средние",
        "Широкие", "Высокие", "Выступающие"
    ],
    "Подбородок": [
        "Не помню", "Маленький", "Средний", "Большой",
        "Широкий", "Узкий", "Заострённый", "Закруглённый"
    ],
    "Глаза": [
        "Не помню", "Овальные", "Круглые", "Узкие",
        "Большие", "Маленькие", "Глубоко посаженные"
    ],
    "Посадка глаз": [
        "Не помню", "Близко посаженные",
        "Среднее расстояние", "Широко посаженные"
    ],
    "Цвет глаз": [
        "Не помню", "Карие", "Светло-карие", "Голубые",
        "Серые", "Зелёные", "Чёрные"
    ],
    "Брови": [
        "Не помню", "Тонкие", "Средние", "Густые",
        "Широкие", "Прямые", "Изогнутые"
    ],
    "Нос": [
        "Не помню", "Прямой", "Курносый", "С горбинкой",
        "Широкий", "Узкий", "Длинный", "Короткий"
    ],
    "Кончик носа": [
        "Не помню", "Приподнятый", "Опущенный",
        "Закруглённый", "Заострённый", "Широкий"
    ],
    "Губы": [
        "Не помню", "Тонкие", "Средние", "Полные",
        "Верхняя губа тоньше", "Нижняя губа тоньше"
    ],
    "Ширина рта": [
        "Не помню", "Узкий", "Средний", "Широкий"
    ],
    "Уши": [
        "Не помню", "Маленькие", "Средние", "Большие",
        "Оттопыренные", "Прижатые"
    ],
    "Длина волос": [
        "Не помню", "Лысый", "Очень короткие",
        "Короткие", "Средние", "Длинные"
    ],
    "Причёска": [
        "Не помню", "Прямые", "Волнистые", "Кудрявые",
        "Зачёс назад", "Пробор", "Ёжик"
    ],
    "Цвет волос": [
        "Не помню", "Чёрные", "Тёмно-каштановые",
        "Каштановые", "Русые", "Светлые", "Седые", "Рыжие"
    ],
    "Растительность на лице": [
        "Не помню", "Без растительности", "Усы",
        "Короткая борода", "Полная борода",
        "Щетина", "Усы и борода"
    ]
}


SLIDERS = {
    "Ширина лица": "face_width",
    "Размер глаз": "eye_size",
    "Ширина носа": "nose_width",
    "Ширина губ": "lips_width",
    "Длина подбородка": "chin_length",
    "Ширина нижней челюсти": "jaw_width"
}


def default_features():
    return {
        name: "Не помню"
        for name in FEATURES
    }


def load_image(source):
    """Преобразование результата генерации в PIL Image."""

    if isinstance(source, Image.Image):
        return source.convert("RGB").copy()

    return Image.open(source).convert("RGB")


def build_prompt(data, gender, age, extra):
    description = []

    if gender != "Не указан":
        description.append(f"Пол: {gender}")

    if age != "Не помню":
        description.append(f"Возраст: {age}")

    for name, value in data.items():
        if value != "Не помню":
            description.append(f"{name}: {value}")

    if extra.strip():
        description.append(
            f"Особые приметы: {extra.strip()}"
        )

    description_text = "\n".join(description)

    return f"""
Create one realistic forensic reference portrait.

PERSON DESCRIPTION:
{description_text}

VISUAL REQUIREMENTS:
- One person, frontal view, looking directly at camera.
- Entire head visible, including both ears and chin.
- Natural human facial anatomy and proportions.
- Neutral facial expression.
- Neutral light gray background.
- Realistic skin texture and natural lighting.
- Professional forensic reference photograph.
- No cartoon, no anime, no illustration, no painting.
- Preserve the described facial characteristics.
- Short hair must remain short.
- Bald means completely without hair.
- A turned-up nose must have a visibly raised tip.
- Do not replace a described nose with a pointed straight nose.
- Do not invent unreported distinctive features.
- Do not infer ethnicity or nationality.
- Do not add text or decorative elements.

This is an illustrative reference image,
not a biometric identification result.
""".strip()


def generate_and_save(data):
    """Создаёт первоначальный портрет и сохраняет оригинал."""

    prompt = build_prompt(
        data,
        st.session_state["portrait_gender"],
        st.session_state["portrait_age"],
        st.session_state["portrait_extra"]
    )

    image_result, seed = generate_portrait(prompt)

    original_image = load_image(image_result)

    # Сохраняем исходник отдельно.
    st.session_state["portrait_base_image"] = (
        original_image.copy()
    )

    st.session_state["portrait_image"] = (
        original_image.copy()
    )

    st.session_state["portrait_seed"] = seed
    st.session_state["portrait_prompt"] = prompt
    st.session_state["portrait_features"] = data.copy()

    # Сбрасываем ручные изменения для нового портрета.
    for key in SLIDERS.values():
        st.session_state[key] = 0


def show_constructor():

    st.title("Конструктор субъективного портрета")

    st.caption(
        "Первоначальная генерация и последующая "
        "ручная корректировка черт лица"
    )

    st.info(
        "Демонстрационная версия. Используйте только "
        "вымышленные данные."
    )

    st.warning(
        "Изображение является ориентирующим материалом "
        "и не устанавливает личность человека."
    )

    # Инициализация состояния приложения.

    if "portrait_features" not in st.session_state:
        st.session_state["portrait_features"] = default_features()

    if "portrait_image" not in st.session_state:
        st.session_state["portrait_image"] = None

    if "portrait_base_image" not in st.session_state:
        st.session_state["portrait_base_image"] = None

    if "portrait_gender" not in st.session_state:
        st.session_state["portrait_gender"] = "Мужской"

    if "portrait_age" not in st.session_state:
        st.session_state["portrait_age"] = "26–35 лет"

    if "portrait_extra" not in st.session_state:
        st.session_state["portrait_extra"] = ""

    # Анкета.

    data = st.session_state["portrait_features"].copy()

    st.header("1. Общие характеристики")

    col1, col2 = st.columns(2)

    with col1:
        st.selectbox(
            "Пол",
            ["Не указан", "Мужской", "Женский"],
            key="portrait_gender"
        )

    with col2:
        st.selectbox(
            "Возраст",
            [
                "Не помню",
                "18–25 лет",
                "26–35 лет",
                "36–45 лет",
                "46–55 лет",
                "56–65 лет",
                "Старше 65 лет"
            ],
            key="portrait_age"
        )

    st.divider()

    st.header("2. Характеристики внешности")

    tabs = st.tabs([
        "Лицо",
        "Глаза и брови",
        "Нос и рот",
        "Волосы и уши"
    ])

    groups = [
        [
            "Форма лица",
            "Ширина лица",
            "Лоб",
            "Скулы",
            "Подбородок"
        ],
        [
            "Глаза",
            "Посадка глаз",
            "Цвет глаз",
            "Брови"
        ],
        [
            "Нос",
            "Кончик носа",
            "Губы",
            "Ширина рта"
        ],
        [
            "Уши",
            "Длина волос",
            "Причёска",
            "Цвет волос",
            "Растительность на лице"
        ]
    ]

    for tab, group in zip(tabs, groups):

        with tab:

            for feature in group:

                options = FEATURES[feature]

                current_value = data.get(
                    feature,
                    "Не помню"
                )

                index = (
                    options.index(current_value)
                    if current_value in options
                    else 0
                )

                data[feature] = st.selectbox(
                    feature,
                    options,
                    index=index,
                    key=f"feature_{feature}"
                )

    st.text_area(
        "Особые приметы и дополнительные сведения",
        key="portrait_extra",
        placeholder="Шрамы, родинки, особенности кожи..."
    )

    st.session_state["portrait_features"] = data.copy()

    st.divider()

    # Первоначальная генерация.

    st.header("3. Первоначальное создание портрета")

    if st.button(
        "Создать первоначальный портрет",
        type="primary",
        use_container_width=True
    ):

        try:
            with st.spinner("Создаём первоначальный портрет..."):
                generate_and_save(data)

            st.success("Первоначальный портрет создан.")

        except Exception as error:
            st.error(f"Ошибка генерации: {error}")

    base_image = st.session_state.get(
        "portrait_base_image"
    )

    # Ручная корректировка.

    if base_image is not None:

        st.divider()

        st.header("4. Ручная корректировка лица")

        st.write(
            "Перемещайте ползунки. Изменения применяются "
            "к исходному портрету без повторной генерации."
        )

        st.caption(
            "Значение 0 означает отсутствие изменения. "
            "Положительные и отрицательные значения "
            "изменяют форму в противоположных направлениях."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Форма лица")

            face_width = st.slider(
                "Ширина лица",
                -30, 30, 0,
                key="face_width"
            )

            jaw_width = st.slider(
                "Ширина нижней челюсти",
                -30, 30, 0,
                key="jaw_width"
            )

            chin_length = st.slider(
                "Длина подбородка",
                -30, 30, 0,
                key="chin_length"
            )

        with col2:
            st.subheader("Черты лица")

            eye_size = st.slider(
                "Размер глаз",
                -30, 30, 0,
                key="eye_size"
            )

            nose_width = st.slider(
                "Ширина носа",
                -30, 30, 0,
                key="nose_width"
            )

            lips_width = st.slider(
                "Ширина губ",
                -30, 30, 0,
                key="lips_width"
            )

        if st.button(
            "Сбросить ручные изменения",
            use_container_width=True
        ):
            for key in SLIDERS.values():
                st.session_state[key] = 0

            st.rerun()

        adjustments = {
            name: st.session_state[key]
            for name, key in SLIDERS.items()
        }

        # Каждый раз используем оригинал,
        # а не результат предыдущей деформации.

        try:
            if any(adjustments.values()):

                edited_image = morph_face(
                    base_image,
                    adjustments
                )

            else:
                edited_image = base_image.copy()

            st.session_state["portrait_image"] = (
                edited_image.copy()
            )

            st.divider()

            st.header("5. Предварительный просмотр")

            image_col1, image_col2 = st.columns(2)

            with image_col1:
                st.subheader("Исходный портрет")
                st.image(
                    base_image,
                    width=350
                )

            with image_col2:
                st.subheader("Ручная корректировка")
                st.image(
                    edited_image,
                    width=350
                )

            st.success(
                "Изменения применены локально. "
                "Повторная генерация ИИ не выполнялась."
            )

            st.caption(
                f"Seed первоначальной генерации: "
                f"{st.session_state.get('portrait_seed', 'не указан')}"
            )

            st.divider()

            st.header("6. Сохранение результата")

            image_buffer = BytesIO()
            edited_image.save(
                image_buffer,
                format="PNG"
            )

            st.download_button(
                "Скачать текущий портрет",
                data=image_buffer.getvalue(),
                file_name="subjective_portrait.png",
                mime="image/png",
                use_container_width=True
            )

            with st.expander("Описание текущего портрета"):

                for name, value in data.items():

                    if value != "Не помню":
                        st.write(f"**{name}:** {value}")

                if st.session_state["portrait_extra"]:
                    st.write(
                        "**Особые приметы:**",
                        st.session_state["portrait_extra"]
                    )

        except Exception as error:

            st.error(
                f"Не удалось выполнить ручную корректировку: {error}"
            )

    else:

        st.info(
            "Сначала создайте первоначальный портрет. "
            "После этого появятся инструменты ручной корректировки."
        )
