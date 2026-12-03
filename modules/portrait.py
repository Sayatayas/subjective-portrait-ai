
def create_portrait_description(portrait_data):
    """
    Формирует структурированное описание внешности
    на основании ответов очевидца.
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
    Формирует усиленный промпт для генерации
    ориентирующего портрета.
    """

    description = create_portrait_description(portrait_data)

    # Формируем список признаков, которые необходимо
    # воспроизвести с особой точностью.

    priority_features = [
        "Форма лица",
        "Ширина лица",
        "Форма носа",
        "Кончики носа",
        "Длина волос",
        "Причёска",
        "Губы",
        "Ширина рта",
        "Форма глаз",
        "Брови"
    ]

    priority_description = []

    for feature in priority_features:
        value = portrait_data.get(feature, "")

        if value and value != "Не запомнил":
            priority_description.append(
                f"- {feature}: {value}"
            )

    priority_text = "\n".join(priority_description)

    prompt = f"""
Create a highly photorealistic forensic reference portrait
of a fictional person.

The portrait must be based strictly on the witness description.

FULL APPEARANCE DESCRIPTION:
{description}

HIGHEST PRIORITY FEATURES:
The following features are especially important.
Reproduce each one as accurately as possible.

{priority_text}

CRITICAL REQUIREMENTS FOR HAIR:

- Follow the specified hair length exactly.
- Short hair must visibly look short.
- Do not generate medium-length or long hair
  when short hair is specified.
- Do not add hair extending to the neck or shoulders
  when the description specifies short hair.
- Preserve the specified hairstyle and hair texture.
- Do not change the hair color.

CRITICAL REQUIREMENTS FOR THE NOSE:

- Reproduce the specified nose shape.
- If the nose is described as upturned or snub,
  it must visibly have an upturned nasal tip.
- Do not replace an upturned nose with a straight,
  pointed or sharply projecting nose.
- Preserve the specified characteristics of the nasal tip.
- Do not exaggerate the nose beyond the description.

CRITICAL REQUIREMENTS FOR FACIAL FEATURES:

- Preserve the specified face shape and face width.
- Preserve the specified lip thickness and fullness.
- Preserve the specified mouth width.
- Preserve the eye shape and eyebrow characteristics.
- Preserve the chin and cheekbone characteristics.
- Do not replace individual features with generic
  or average-looking facial features.

GENERAL RULES:

- Every specified feature must be treated as important.
- Do not ignore or contradict the witness description.
- Do not beautify, idealize or stylize the face.
- Do not artificially improve facial symmetry.
- Do not invent scars, moles, tattoos or other marks.
- Do not add accessories that were not specified.
- If a feature is unknown, do not invent it.
- Do not infer ethnicity or nationality.
- Do not use stereotypical ethnic appearance templates.
- Do not substitute one physical characteristic
  for another.

IMAGE COMPOSITION:

- Front-facing head and shoulders portrait.
- Entire face clearly visible.
- Neutral facial expression.
- Natural head proportions.
- Plain light gray background.
- Realistic skin texture.
- Soft, even lighting.
- Sharp focus.
- No artistic effects.
- No cinematic styling.
- No exaggerated facial features.

The image must represent the witness description,
not an idealized or generalized human face.

This is an orienting reference image only,
not biometric identification or proof of identity.
"""

    return prompt.strip()
