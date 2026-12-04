
from PIL import Image, ImageDraw, ImageFilter


def morph_face(image_source, adjustments):
    """
    Локальная 2D-деформация области лица.
    Использует только Pillow.
    Исходное изображение не изменяется.
    """

    if isinstance(image_source, Image.Image):
        image = image_source.convert("RGB").copy()
    else:
        image = Image.open(image_source).convert("RGB")

    width, height = image.size

    # Ограничиваем обработку центральной областью портрета.
    left = int(width * 0.18)
    right = int(width * 0.82)
    top = int(height * 0.12)
    bottom = int(height * 0.92)

    crop = image.crop((left, top, right, bottom))

    crop_width, crop_height = crop.size

    features = {
        "left_cheek": (0.34, 0.55),
        "right_cheek": (0.66, 0.55),
        "left_jaw": (0.37, 0.70),
        "right_jaw": (0.63, 0.70),
        "left_eye": (0.40, 0.40),
        "right_eye": (0.60, 0.40),
        "nose": (0.50, 0.53),
        "mouth": (0.50, 0.67),
        "chin": (0.50, 0.79),
    }

    def gaussian(x, y, cx, cy, rx, ry):
        distance = (
            ((x - cx) / rx) ** 2
            + ((y - cy) / ry) ** 2
        ) ** 0.5

        return max(0.0, 1.0 - distance) ** 2

    face_width = adjustments.get("face_width", 0) / 30
    jaw_width = adjustments.get("jaw_width", 0) / 30
    chin_length = adjustments.get("chin_length", 0) / 30
    eye_size = adjustments.get("eye_size", 0) / 30
    nose_width = adjustments.get("nose_width", 0) / 30
    lips_width = adjustments.get("lips_width", 0) / 30

    def displacement(x, y):
        dx = 0.0
        dy = 0.0

        # Ширина щёк
        for side, direction in [
            ("left_cheek", -1),
            ("right_cheek", 1),
        ]:
            cx, cy = features[side]
            influence = gaussian(
                x, y, cx, cy, 0.12, 0.12
            )

            dx += direction * face_width * 0.035 * influence

        # Ширина нижней челюсти
        for side, direction in [
            ("left_jaw", -1),
            ("right_jaw", 1),
        ]:
            cx, cy = features[side]
            influence = gaussian(
                x, y, cx, cy, 0.10, 0.10
            )

            dx += direction * jaw_width * 0.025 * influence

        # Размер глаз
        for side in ["left_eye", "right_eye"]:
            cx, cy = features[side]
            influence = gaussian(
                x, y, cx, cy, 0.055, 0.035
            )

            dx += (x - cx) * eye_size * 0.20 * influence
            dy += (y - cy) * eye_size * 0.20 * influence

        # Ширина носа
        cx, cy = features["nose"]
        influence = gaussian(
            x, y, cx, cy, 0.045, 0.055
        )

        dx += (x - cx) * nose_width * 0.35 * influence

        # Ширина губ
        cx, cy = features["mouth"]
        influence = gaussian(
            x, y, cx, cy, 0.075, 0.035
        )

        dx += (x - cx) * lips_width * 0.35 * influence

        # Длина подбородка
        cx, cy = features["chin"]
        influence = gaussian(
            x, y, cx, cy, 0.10, 0.09
        )

        dy += chin_length * 0.035 * influence

        return dx, dy

    # Строим сетку только внутри области лица.
    columns = 32
    rows = 40

    x_points = [
        round(i * crop_width / columns)
        for i in range(columns + 1)
    ]

    y_points = [
        round(i * crop_height / rows)
        for i in range(rows + 1)
    ]

    source_points = []

    for local_y in y_points:
        row_points = []

        for local_x in x_points:
            original_x = left + local_x
            original_y = top + local_y

            nx = original_x / width
            ny = original_y / height

            dx, dy = displacement(nx, ny)

            source_x = local_x - dx * width
            source_y = local_y - dy * height

            row_points.append((source_x, source_y))

        source_points.append(row_points)

    mesh = []

    for row in range(rows):
        for col in range(columns):
            x0 = x_points[col]
            y0 = y_points[row]
            x1 = x_points[col + 1]
            y1 = y_points[row + 1]

            if x1 <= x0 or y1 <= y0:
                continue

            quad = (
                source_points[row][col]
                + source_points[row][col + 1]
                + source_points[row + 1][col + 1]
                + source_points[row + 1][col]
            )

            mesh.append(((x0, y0, x1, y1), quad))

    transformed = crop.transform(
        crop.size,
        Image.Transform.MESH,
        mesh,
        resample=Image.Resampling.BICUBIC
    )

    # Мягкая маска ограничивает область смешивания.
    mask = Image.new("L", crop.size, 0)
    draw = ImageDraw.Draw(mask)

    draw.ellipse(
        (
            int(crop_width * 0.08),
            int(crop_height * 0.02),
            int(crop_width * 0.92),
            int(crop_height * 0.98),
        ),
        fill=255
    )

    mask = mask.filter(
        ImageFilter.GaussianBlur(
            radius=max(8, int(width * 0.015))
        )
    )

    # Смешиваем изменённую область с оригиналом.
    result = image.copy()

    original_crop = image.crop(
        (left, top, right, bottom)
    )

    blended_crop = Image.composite(
        transformed,
        original_crop,
        mask
    )

    result.paste(blended_crop, (left, top))

    return result
