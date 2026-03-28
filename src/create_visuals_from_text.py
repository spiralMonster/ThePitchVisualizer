import os
import torch
from dotenv import load_dotenv

import open_clip
from langchain_openai import ChatOpenAI
from langchain_mistralai import ChatMistralAI
from langchain_groq import ChatGroq
from langchain_cohere import ChatCohere

from agents.VisualCreatingAgent.build_visual_creating_agent import BuildVisualCreatingAgent

load_dotenv()


def CreateVisualsFromText(text:str,visual_style:str)-> dict:
    print(f"[START] Creating Visuals from the text.")

    # Initializing LLM Models:
    llm_models=[
        ChatMistralAI(
            model="mistral-large-latest",
            temperature=0.0,
            max_retries=3,
            api_key=os.environ["MISTRAL_API_KEY"]

        ),
        ChatGroq(
            model="qwen/qwen3-32b",
            api_key=os.environ["GROQ_API_KEY"],
            max_retries=3,
            temperature=0.0
        ),
        ChatCohere(
            cohere_api_key=os.environ["COHERE_API_KEY"],
            max_retries=3,
            temperature=0.0
        )
    ]

    # Initializing OpenClip Model for Evaluation Agent:
    open_clip_model,image_tokenizer=open_clip.create_model_from_pretrained('hf-hub:laion/CLIP-ViT-B-32-laion2B-s34B-b79K')
    text_tokenizer=open_clip.get_tokenizer('hf-hub:laion/CLIP-ViT-B-32-laion2B-s34B-b79K')

    # Initializing Agent for creating visuals from text:
    print(f"[INFO] Mutli-Agent based system for creating visuals initialized")
    agent=BuildVisualCreatingAgent()

    # Invoking Agent:
    result=agent.invoke({
        "user_input":text,
        "visual_style":visual_style,
        "num_generated_images":0,
        "llm_models":llm_models,
        "stable_diff_token":[os.environ["STABLE_DIFF_TOKEN1"],os.environ["STABLE_DIFF_TOKEN2"]],
        "flux_token": [os.environ["FLUX_TOKEN1"],os.environ["FLUX_TOKEN2"]],
        "glm_token":[os.environ["GLM_TOKEN1"],os.environ["GLM_TOKEN2"]],
        "open_clip_model":open_clip_model,
        "image_tokenizer":image_tokenizer,
        "text_tokenizer":text_tokenizer,
        "segments":[],
        "generated_prompts":[],
        "previously_generated_images":[]


    })

    # Saving generated visuals:
    img_paths=[]
    for ind,img in enumerate(result["previously_generated_images"]):
        path = f"{ind}.jpg"

        img=img.convert("RGB")
        img.save(path,"JPEG")
        img_paths.append(path)


    response={
        "img_paths":img_paths,
        "segments":result["segments"],
        "generated_prompts":result["generated_prompts"]
    }

    print(f"[END] Visuals created from the text.")

    return response













