
import streamlit as st

from modules.generator import generate_portrait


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


def default_features():
    return {
        name: "Не помню"
        for name in FEATURES
    }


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
        description.append(f"Особые приметы: {extra.strip()}")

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
- Do not add text, accessories or decorative elements.

This is an illustrative reference image,
not a biometric identification result.
""".strip()


def generate_and_save(data):
    prompt = build_prompt(
        data,
        st.session_state["portrait_gender"],
        st.session_state["portrait_age"],
        st.session_state["portrait_extra"]
    )

    image, seed = generate_portrait(prompt)

    st.session_state["portrait_image"] = image
    st.session_state["portrait_seed"] = seed
    st.session_state["portrait_prompt"] = prompt
    st.session_state["portrait_features"] = data.copy()


def show_constructor():

    st.title("Конструктор субъективного портрета")

    st.caption(
        "Создание одного портрета с последовательной "
        "корректировкой отдельных характеристик"
    )

    st.info(
        "Демонстрационная версия. Используйте только "
        "вымышленные данные."
    )

    st.warning(
        "Изображение является ориентирующим материалом "
        "и не устанавливает личность человека."
    )

    if "portrait_features" not in st.session_state:
        st.session_state["portrait_features"] = default_features()

    if "portrait_image" not in st.session_state:
        st.session_state["portrait_image"] = None

    if "portrait_gender" not in st.session_state:
        st.session_state["portrait_gender"] = "Мужской"

    if "portrait_age" not in st.session_state:
        st.session_state["portrait_age"] = "26–35 лет"

    if "portrait_extra" not in st.session_state:
        st.session_state["portrait_extra"] = ""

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

    st.header("2. Настройка отдельных частей лица")

    st.write(
        "Выберите характеристики, которые запомнил очевидец. "
        "Неизвестные признаки можно оставить без изменений."
    )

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

                current_value = data.get(
                    feature, "Не помню"
                )

                options = FEATURES[feature]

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

    st.header("3. Создание портрета")

    if st.button(
        "Создать первоначальный портрет",
        type="primary",
        use_container_width=True
    ):

        try:
            with st.spinner("Создаём портрет..."):
                generate_and_save(data)

            st.success("Первоначальный портрет создан.")

        except Exception as error:
            st.error(f"Ошибка генерации: {error}")

    image = st.session_state.get("portrait_image")

    if image is not None:

        st.divider()

        st.header("4. Предварительный просмотр")

        st.image(
            image,
            caption="Текущий вариант субъективного портрета",
            width=430
        )

        st.caption(
            f"Seed генерации: "
            f"{st.session_state.get('portrait_seed', 'не указан')}"
        )

        st.divider()

        st.header("5. Корректировка внешности")

        st.write(
            "Измените нужную характеристику выше. "
            "Остальные выбранные признаки сохраняются."
        )

        if st.button(
            "Применить изменения и обновить портрет",
            type="primary",
            use_container_width=True
        ):

            try:
                with st.spinner(
                    "Создаём обновлённый портрет..."
                ):
                    generate_and_save(data)

                st.success(
                    "Портрет обновлён с учётом новых характеристик."
                )

                st.rerun()

            except Exception as error:
                st.error(
                    f"Не удалось обновить портрет: {error}"
                )

        st.divider()

        st.header("6. Сохранение результата")

        st.download_button(
            "Скачать текущий портрет",
            data=(
                open(image, "rb").read()
                if isinstance(image, str)
                else image
            ),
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
