
import cv2
import mediapipe as mp
import numpy as np

from PIL import Image


def morph_face(image_source, adjustments):
    """
    Ручная 2D-корректировка отдельных черт лица.
    Не использует ИИ и не вызывает повторную генерацию.
    """

    # Загружаем исходное изображение
    if isinstance(image_source, Image.Image):
        image = image_source.convert("RGB")
    else:
        image = Image.open(image_source).convert("RGB")

    original = np.array(image)
    height, width = original.shape[:2]

    # Определяем ключевые точки лица
    mp_face_mesh = mp.solutions.face_mesh

    with mp_face_mesh.FaceMesh(
        static_image_mode=True,
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5
    ) as face_mesh:

        results = face_mesh.process(original)

    if not results.multi_face_landmarks:
        raise ValueError(
            "Лицо не обнаружено. Попробуйте использовать "
            "портрет анфас с хорошо видимыми глазами и носом."
        )

    landmarks = results.multi_face_landmarks[0].landmark

    points = np.array([
        [point.x * width, point.y * height]
        for point in landmarks
    ], dtype=np.float32)

    # Поле перемещений
    yy, xx = np.mgrid[0:height, 0:width]

    dx_map = np.zeros((height, width), dtype=np.float32)
    dy_map = np.zeros((height, width), dtype=np.float32)

    def move_point(index, dx, dy, radius):
        """Плавно перемещает область вокруг точки."""

        px, py = points[index]

        distance = (
            (xx - px) ** 2 +
            (yy - py) ** 2
        )

        influence = np.exp(
            -distance / (2 * radius ** 2)
        ).astype(np.float32)

        dx_map[:] += dx * influence
        dy_map[:] += dy * influence

    # 1. Ширина лица
    face_width = adjustments.get("face_width", 0)

    cheek_shift = face_width * width * 0.01

    move_point(234, -cheek_shift, 0, 85)
    move_point(454, cheek_shift, 0, 85)

    # 2. Размер глаз
    eye_size = adjustments.get("eye_size", 0) / 100

    eye_groups = [
        [33, 133, 159, 145],
        [362, 263, 386, 374]
    ]

    for group in eye_groups:
        center = np.mean(points[group], axis=0)

        for index in group:
            px, py = points[index]

            dx = (px - center[0]) * eye_size
            dy = (py - center[1]) * eye_size

            move_point(index, dx, dy, 35)

    # 3. Ширина носа
    nose_width = adjustments.get("nose_width", 0)

    nose_shift = nose_width * width * 0.003

    move_point(98, -nose_shift, 0, 30)
    move_point(327, nose_shift, 0, 30)

    # 4. Ширина губ
    lips_width = adjustments.get("lips_width", 0)

    lips_shift = lips_width * width * 0.004

    move_point(61, -lips_shift, 0, 35)
    move_point(291, lips_shift, 0, 35)

    # 5. Длина подбородка
    chin_length = adjustments.get("chin_length", 0)

    chin_shift = chin_length * height * 0.004

    move_point(152, 0, chin_shift, 65)

    # 6. Ширина нижней челюсти
    jaw_width = adjustments.get("jaw_width", 0)

    jaw_shift = jaw_width * width * 0.001

    move_point(172, -jaw_shift, 0, 55)
    move_point(397, jaw_shift, 0, 55)

    # Обратное отображение пикселей:
    # переносим исходные пиксели в новые положения
    map_x = xx.astype(np.float32) - dx_map
    map_y = yy.astype(np.float32) - dy_map

    result = cv2.remap(
        original,
        map_x,
        map_y,
        interpolation=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE
    )

    return Image.fromarray(result)
