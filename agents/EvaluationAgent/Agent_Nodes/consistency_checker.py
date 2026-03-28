import torch
from agents.EvaluationAgent.agent_state import InputState

def consistency_score(model,image_tokenizer,current_img,previously_generated_imgs):
    if previously_generated_imgs:
        tokenized_current_img=image_tokenizer(current_img).unsqueeze(0)

        previously_generated_tokenized_imgs=[]
        for img in previously_generated_imgs:
            tokenized_img=image_tokenizer(img).unsqueeze(0)
            previously_generated_tokenized_imgs.append(tokenized_img)

        previously_generated_imgs_inp=torch.concat(previously_generated_tokenized_imgs,axis=0)
        with torch.no_grad():
            current_img_features=model.encode_image(tokenized_current_img)
            previously_generated_imgs_features=model.encode_image(previously_generated_imgs_inp)


        cons_score=sum(torch.cosine_similarity(previously_generated_imgs_features,current_img_features).tolist())
        return cons_score



    else:
        return 0.0




def ConsistencyChecker(state:InputState):
    print(f"[STEP-4B] Evaluation based upon the consistency between previous and current generated images (For Segment: {len(state["previously_generated_images"]) + 1})")

    model=state["open_clip_model"]
    image_tokenizer=state["image_tokenizer"]

    current_stable_diff_img=state["current_img_generated_by_stable_diff"]
    current_flux_img=state["current_img_generated_by_flux"]
    current_glm_img=state["current_img_generated_by_glm"]

    previously_generated_images=state["previously_generated_images"]

    stable_diff_cons_score=consistency_score(model,image_tokenizer,current_stable_diff_img,previously_generated_images)
    flux_cons_score=consistency_score(model,image_tokenizer,current_flux_img,previously_generated_images)
    glm_cons_score=consistency_score(model,image_tokenizer,current_glm_img,previously_generated_images)

    stable_diff_final_score=state["stable_diff_score"]+stable_diff_cons_score
    flux_final_score=state["flux_score"]+flux_cons_score
    glm_final_score=state["glm_score"]+glm_cons_score

    scores=torch.tensor(
            [stable_diff_final_score,flux_final_score,glm_final_score]
        ).float()

    final_score=torch.softmax(scores,axis=-1).tolist()

    response={
        "stable_diff_score":final_score[0],
        "flux_score":final_score[1],
        "glm_score":final_score[2]
    }


    return response