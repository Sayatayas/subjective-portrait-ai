
def create_portrait_description(portrait_data):
    """
    Формирует структурированное текстовое описание
    внешности на основании ответов очевидца.
    """

    sections = {
        "Общие сведения": [
            "Пол",
            "Возраст",
            "Рост",
            "Телосложение"
        ],
        "Лицо": [
            "Форма лица",
            "Ширина лица",
            "Скулы",
            "Подбородок"
        ],
        "Глаза и брови": [
            "Форма глаз",
            "Расположение глаз",
            "Цвет глаз",
            "Брови"
        ],
        "Нос и рот": [
            "Форма носа",
            "Кончики носа",
            "Губы",
            "Ширина рта"
        ],
        "Волосы": [
            "Цвет волос",
            "Длина волос",
            "Причёска",
            "Растительность на лице"
        ],
        
        "Дополнительные признаки": [
            "Уши",
            "Особые приметы",
            "Головной убор",
            "Одежда",
            "Аксессуары",
            "Дополнительные сведения"
        ]

    }

    result = []

    for section_name, fields in sections.items():
        section_lines = []

        for field in fields:
            value = portrait_data.get(field, "")

            if value and value != "Не запомнил":
                section_lines.append(f"{field}: {value}")

        if section_lines:
            result.append(section_name + ":")
            result.extend(section_lines)
            result.append("")

    # Информация об условиях наблюдения
    memory_quality = portrait_data.get(
        "Качество воспоминаний", ""
    )

    observation_conditions = portrait_data.get(
        "Условия наблюдения", ""
    )

    if memory_quality or observation_conditions:
        result.append("Условия наблюдения:")

        if memory_quality:
            result.append(
                f"Качество воспоминаний: {memory_quality}"
            )

        if observation_conditions:
            result.append(
                f"Условия наблюдения: {observation_conditions}"
            )

    return "\n".join(result)



def create_ai_prompt(portrait_data):
    """
    Формирует подробное задание для генерации
    ориентирующего портрета.
    """

    description = create_portrait_description(portrait_data)

    prompt = f"""
Create a photorealistic forensic reference portrait
of a fictional person based strictly on the description below.

APPEARANCE DESCRIPTION:
{description}

HIGHEST PRIORITY FACIAL FEATURES:

1. Face shape:
   Reproduce the specified face shape accurately.
   Do not replace a round face with an oval or narrow face.

2. Lips:
   Reproduce the specified lip thickness and fullness.
   Thin lips must visibly remain thin.

3. Mouth width:
   Reproduce the specified mouth width.
   A wide mouth must not become an average-width mouth.

4. Eyes, eyebrows, nose and chin:
   Preserve all specified characteristics.

ADDITIONAL FEATURES:

5. Hair, facial hair, ears and distinctive marks.
6. Headwear, clothing and accessories.

STRICT REQUIREMENTS:

- Do not ignore or replace specified facial features.
- Do not make facial features more symmetrical or attractive.
- Do not invent distinctive marks.
- Do not add accessories that were not specified.
- If headwear is specified, include it in the image.
- If a feature is unknown, do not invent a specific characteristic.
- Do not infer ethnicity or nationality.
- Avoid stereotypical appearance templates.

IMAGE COMPOSITION:

- Front-facing head and shoulders portrait.
- Neutral facial expression.
- Plain light gray background.
- Realistic skin texture.
- Soft, even lighting.
- No artistic effects.

The result is an orienting reference image,
not a biometric identification or proof of identity.
"""

    return prompt.strip()
