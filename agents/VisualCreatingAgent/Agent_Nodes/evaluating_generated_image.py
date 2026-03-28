from agents.EvaluationAgent.evaluation import evaluate
from agents.VisualCreatingAgent.agent_state import EvaluationNodeInputState


def EvaluateGeneratedImage(state:EvaluationNodeInputState):
    print(f"[STEP-4] Evaluating Generated Images: ")
    ind=state["num_generated_images"]

    evaluation_input={
        "narrative_segment":state["segments"][ind],
        "current_img_generated_by_stable_diff":state["current_img_generated_by_stable_diff"],
        "current_img_generated_by_flux":state["current_img_generated_by_flux"],
        "current_img_generated_by_glm":state["current_img_generated_by_glm"],
        "previously_generated_images":state["previously_generated_images"],
        "open_clip_model":state["open_clip_model"],
        "image_tokenizer":state["image_tokenizer"],
        "text_tokenizer":state["text_tokenizer"],
        "stable_diff_score":state["stable_diff_score"],
        "flux_score":state["flux_score"],
        "glm_score":state["glm_score"]

    }

    evaluation_output=evaluate(input_state=evaluation_input)

    return evaluation_output