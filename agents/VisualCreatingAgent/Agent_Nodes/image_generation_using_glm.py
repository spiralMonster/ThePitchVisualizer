import random
from agents.VisualCreatingAgent.agent_state import InputState
from huggingface_hub import InferenceClient


def ImageGenerationUsingGLM(state:InputState):
    print(f"[STEP-3A] Image Generation using Stable Diffusion Model (For Segment: {state["num_generated_images"] + 1}): ")

    client = InferenceClient(
        provider="zai-org",
        api_key=random.choice(state["glm_token"])
    )

    ind = state["num_generated_images"]
    prompt = state["generated_prompts"][ind]

    generated_img = client.text_to_image(
        prompt=prompt,
        model="zai-org/GLM-Image"
    )

    response = {
        "current_img_generated_by_glm": generated_img,
        "glm_score":0.0
    }

    return response



