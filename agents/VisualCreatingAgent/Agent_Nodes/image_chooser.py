import torch
from agents.VisualCreatingAgent.agent_state import ImageChooserInputState

def ImageChooser(state:ImageChooserInputState):
    print(f"[STEP-5] Choosing the best generated image.")

    stable_diff_score=state["stable_diff_score"]
    flux_score=state["flux_score"]
    glm_score=state["glm_score"]

    scores=torch.tensor(
        [stable_diff_score,flux_score,glm_score]
    )

    max_ind=torch.argmax(scores).item()

    if max_ind==0:
        state["previously_generated_images"].append(state["current_img_generated_by_stable_diff"])

    elif max_ind==1:
        state["previously_generated_images"].append(state["current_img_generated_by_flux"])


    else:
        state["previously_generated_images"].append(state["current_img_generated_by_glm"])


    state["num_generated_images"]+=1

    return state





