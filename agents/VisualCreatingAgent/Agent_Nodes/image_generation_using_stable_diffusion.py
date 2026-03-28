import random
from agents.VisualCreatingAgent.agent_state import InputState
from huggingface_hub import InferenceClient


def ImageGenerationUsingStableDiff(state:InputState):
    print(f"[STEP-3C] Image Generation using GLM Model (for segment {state["num_generated_images"] + 1}): ")

    client=InferenceClient(
        provider="replicate",
        api_key=random.choice(state["stable_diff_token"])
    )

    ind=state["num_generated_images"]
    prompt=state["generated_prompts"][ind]

    generated_img=client.text_to_image(
        prompt=prompt,
        model="stabilityai/stable-diffusion-3.5-large"
    )

    response={
        "current_img_generated_by_stable_diff":generated_img,
        "stable_diff_score": 0.0
    }

    return response



