import random
from agents.VisualCreatingAgent.agent_state import InputState
from huggingface_hub import InferenceClient


def ImageGenerationUsingFlux(state:InputState):
    print(f"[STEP-3B] Image Generation using FLUX Model (For Segment: {state["num_generated_images"] + 1}): ")

    client = InferenceClient(
        provider="replicate",
        api_key=random.choice(state["flux_token"])
    )

    ind = state["num_generated_images"]
    prompt = state["generated_prompts"][ind]

    generated_img = client.text_to_image(
        prompt=prompt,
        model="black-forest-labs/FLUX.1-dev"
    )

    response = {
        "current_img_generated_by_flux": generated_img,
        "flux_score":0.0
    }

    return response



