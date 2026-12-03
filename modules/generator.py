
from gradio_client import Client, handle_file
import streamlit as st


SPACE_ID = "black-forest-labs/FLUX.2-klein-9B"


def generate_portrait(prompt):
    """
    Отправляет описание внешности в FLUX.2 Klein 9B.
    Возвращает изображение и seed.
    """

    try:
        token = st.secrets["HF_TOKEN"]

        client = Client(
            SPACE_ID,
            hf_token=token
        )

        result = client.predict(
            prompt=prompt,
            input_images=[],
            mode_choice="Distilled (4 steps)",
            seed=0,
            randomize_seed=True,
            width=768,
            height=1024,
            num_inference_steps=4,
            guidance_scale=1.0,
            prompt_upsampling=False,
            api_name="/infer"
        )

        image_path, seed = result

        return image_path, seed

    except Exception as error:
        raise RuntimeError(
            f"Не удалось создать портрет: {error}"
        )
