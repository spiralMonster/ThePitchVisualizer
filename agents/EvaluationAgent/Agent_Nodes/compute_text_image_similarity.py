import torch
from agents.EvaluationAgent.agent_state import InputState


def TextImageSimilarityComputer(state:InputState):
    print(f"[STEP-4A] Evaluation based upon the similarity between segment and generated image (For Segment: {len(state["previously_generated_images"])+1})")

    model=state["open_clip_model"]
    text_tokenizer=state["text_tokenizer"]
    image_tokenizer=state["image_tokenizer"]

    text = state["narrative_segment"]

    stable_diff_img=state["current_img_generated_by_stable_diff"]
    flux_img=state["current_img_generated_by_flux"]
    glm_img=state["current_img_generated_by_glm"]

    tokenized_stable_diff_img=image_tokenizer(stable_diff_img).unsqueeze(0)
    tokenized_flux_img=image_tokenizer(flux_img).unsqueeze(0)
    tokenized_glm_img=image_tokenizer(glm_img).unsqueeze(0)

    img_inp=torch.concat([tokenized_stable_diff_img,tokenized_flux_img,tokenized_glm_img],axis=0)
    tokenized_text=text_tokenizer([text])

    with torch.no_grad():
        img_features=model.encode_image(img_inp)
        text_features=model.encode_text(tokenized_text)


    similarity_score=torch.cosine_similarity(img_features,text_features).tolist()

    response={
        "stable_diff_score":state["stable_diff_score"]+similarity_score[0],
        "flux_score":state["flux_score"]+similarity_score[1],
        "glm_score":state["glm_score"]+similarity_score[2]
    }

    return response

