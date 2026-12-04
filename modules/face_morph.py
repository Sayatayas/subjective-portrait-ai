
from PIL import Image


def morph_face(image_source, adjustments):
    """
    Экспериментальная 2D-деформация портрета средствами Pillow.
    Не использует OpenCV, MediaPipe или NumPy.
    """

    if isinstance(image_source, Image.Image):
        image = image_source.convert("RGB")
    else:
        image = Image.open(image_source).convert("RGB")

    width, height = image.size

    # Координаты предполагаемого лица в изображении.
    # Рассчитано на портрет анфас с лицом примерно по центру.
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
        return (
            ((x - cx) / rx) ** 2
            + ((y - cy) / ry) ** 2
        ) ** 0.5

    def displacement(x, y):
        dx = 0.0
        dy = 0.0

        face_width = adjustments.get("face_width", 0) / 30
        jaw_width = adjustments.get("jaw_width", 0) / 30
        chin_length = adjustments.get("chin_length", 0) / 30
        eye_size = adjustments.get("eye_size", 0) / 30
        nose_width = adjustments.get("nose_width", 0) / 30
        lips_width = adjustments.get("lips_width", 0) / 30

        # Ширина щёк
        for side, direction in [
            ("left_cheek", -1),
            ("right_cheek", 1),
        ]:
            cx, cy = features[side]
            influence = max(
                0,
                1 - gaussian(x, y, cx, cy, 0.12, 0.12)
            ) ** 2

            dx += direction * face_width * 0.035 * influence

        # Ширина нижней челюсти
        for side, direction in [
            ("left_jaw", -1),
            ("right_jaw", 1),
        ]:
            cx, cy = features[side]
            influence = max(
                0,
                1 - gaussian(x, y, cx, cy, 0.10, 0.10)
            ) ** 2

            dx += direction * jaw_width * 0.025 * influence

        # Размер глаз
        for side in ["left_eye", "right_eye"]:
            cx, cy = features[side]
            distance = gaussian(x, y, cx, cy, 0.055, 0.035)
            influence = max(0, 1 - distance) ** 2

            dx += (x - cx) * eye_size * 0.20 * influence
            dy += (y - cy) * eye_size * 0.20 * influence

        # Ширина носа
        cx, cy = features["nose"]
        influence = max(
            0,
            1 - gaussian(x, y, cx, cy, 0.045, 0.055)
        ) ** 2

        dx += (x - cx) * nose_width * 0.35 * influence

        # Ширина губ
        cx, cy = features["mouth"]
        influence = max(
            0,
            1 - gaussian(x, y, cx, cy, 0.075, 0.035)
        ) ** 2

        dx += (x - cx) * lips_width * 0.35 * influence

        # Длина подбородка
        cx, cy = features["chin"]
        influence = max(
            0,
            1 - gaussian(x, y, cx, cy, 0.10, 0.09)
        ) ** 2

        dy += chin_length * 0.035 * influence

        return dx, dy

    # Создаём сетку для плавной деформации.
    columns = 32
    rows = 40

    x_points = [
        round(i * width / columns)
        for i in range(columns + 1)
    ]
    y_points = [
        round(i * height / rows)
        for i in range(rows + 1)
    ]

    source_points = []

    for y in y_points:
        row_points = []

        for x in x_points:
            nx = x / width
            ny = y / height

            dx, dy = displacement(nx, ny)

            source_x = x - dx * width
            source_y = y - dy * height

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

            top_left = source_points[row][col]
            top_right = source_points[row][col + 1]
            bottom_right = source_points[row + 1][col + 1]
            bottom_left = source_points[row + 1][col]

            quad = (
                top_left
                + top_right
                + bottom_right
                + bottom_left
            )

            mesh.append(((x0, y0, x1, y1), quad))

    result = image.transform(
        (width, height),
        Image.Transform.MESH,
        mesh,
        resample=Image.Resampling.BICUBIC
    )

    return result
