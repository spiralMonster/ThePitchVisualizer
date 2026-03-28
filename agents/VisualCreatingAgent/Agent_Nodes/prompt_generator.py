import time
import random
from langchain_core.prompts import ChatPromptTemplate
from utils.specs.prompt_generator_specs import Prompt_Generator_Specs
from agents.VisualCreatingAgent.agent_state import InputState

def generate_prompt(segment,llm_models,visual_style):
    llm_model=random.choice(llm_models).with_structured_output(Prompt_Generator_Specs)

    sys_message="""
    You are an experienced visual content creator with a solid understanding about the visual features such as brightness, contrast, cue,etc.
    Depending upon the user query, you have to create an accurate prompt which can be fed to Image Generator foundational model.
    The prompt should be detailed with the clear and concise instructions, so that there is no ambiguity for generating the image.
    Strictly make sure that the user's recommended visual style should be highlighted in the prompt.
    """

    user_message=f"""
    Create the prompt for image generation model for the following scenario:
    {segment}
    The visual style should be: {visual_style}
    """

    prompt=ChatPromptTemplate.from_messages([
        ("system",sys_message),
        ("human","{user_message}")
    ])

    chain=prompt|llm_model

    result=chain.invoke(
        {
            "user_message":user_message
        }
    )

    return result.prompt

def Prompt_Generator(state:InputState):
    print(f"[STEP-2] Prompt Generation: ")

    segments=state["segments"]
    llm_models=state["llm_models"]
    visual_style=state["visual_style"]

    generated_prompts=[]

    for segment in segments:
        prompt=generate_prompt(segment,llm_models,visual_style)
        generated_prompts.append(prompt)
        time.sleep(3)


    response={
        "generated_prompts":generated_prompts
    }

    return response
