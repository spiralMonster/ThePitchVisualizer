import random
from langchain_core.prompts import ChatPromptTemplate
from agents.VisualCreatingAgent.agent_state import InputState
from utils.specs.narrative_segmentation_specs import Narrative_Segmentation_Specs

def Narrative_Segmentation(state:InputState):
    print(f"[STEP-1] Narrative Segmentation: ")

    user_input=state["user_input"]
    llm_model=random.choice(state["llm_models"]).with_structured_output(Narrative_Segmentation_Specs)

    template="""
    The user has provided you a text paragraph.
    Your job is to identify and return the logical scenes or the key phrases in the paragraph.
    ** Important Note: Return at least three logical scenes or the key phrases from the paragraph.
    
    Text Paragraph:
    {text_paragraph}
    """

    prompt=ChatPromptTemplate.from_template(template=template,input_variable=user_input)
    chain=prompt|llm_model

    result=chain.invoke(
        {
            "text_paragraph":user_input
        }
    )

    segments=result.segments

    assert len(segments)>=3, "The number of segments should be at least three!!!"

    response={
        "segments":segments[:3]
    }

    return response