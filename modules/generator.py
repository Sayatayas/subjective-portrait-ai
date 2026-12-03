
import streamlit as st
from gradio_client import Client


SPACE_ID = "black-forest-labs/FLUX.2-klein-9B"


def generate_portrait(prompt):
    """
    Генерация ориентирующего портрета через FLUX.2 Klein 9B.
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
            guidance_scale=1,
            prompt_upsampling=False,
            api_name="/generate"
        )

        image_result, seed = result

        return image_result, seed

    except Exception as error:
        raise RuntimeError(
            f"Ошибка генерации портрета: {error}"
        )
