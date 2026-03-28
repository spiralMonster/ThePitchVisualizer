import os
from langgraph.graph import StateGraph,END,START
from agents.VisualCreatingAgent.agent_state import InputState,OutputState,OverallState

from agents.VisualCreatingAgent.Agent_Nodes.narrative_segmentation import Narrative_Segmentation
from agents.VisualCreatingAgent.Agent_Nodes.prompt_generator import Prompt_Generator
from agents.VisualCreatingAgent.Agent_Nodes.image_generation import ImageGeneration
from agents.VisualCreatingAgent.Agent_Nodes.image_generation_using_stable_diffusion import ImageGenerationUsingStableDiff
from agents.VisualCreatingAgent.Agent_Nodes.image_generation_using_flux import ImageGenerationUsingFlux
from agents.VisualCreatingAgent.Agent_Nodes.image_generation_using_glm import ImageGenerationUsingGLM
from agents.VisualCreatingAgent.Agent_Nodes.evaluating_generated_image import EvaluateGeneratedImage
from agents.VisualCreatingAgent.Agent_Nodes.image_chooser import ImageChooser

from  agents.VisualCreatingAgent.Agent_Edges.deciding_generation import DecidingGeneration

def BuildVisualCreatingAgent():
    builder=StateGraph(OverallState,input_schema=InputState,output_schema=OutputState)

    builder.add_node("narrative_segmentation",Narrative_Segmentation)
    builder.add_node("prompt_generator",Prompt_Generator)
    builder.add_node("image_generation",ImageGeneration)
    builder.add_node("img_gen_using_stable_diff",ImageGenerationUsingStableDiff)
    builder.add_node("img_gen_using_flux",ImageGenerationUsingFlux)
    builder.add_node("img_gen_using_glm",ImageGenerationUsingGLM)
    builder.add_node("image_evaluator",EvaluateGeneratedImage)
    builder.add_node("image_chooser",ImageChooser)

    builder.add_edge(START,"narrative_segmentation")
    builder.add_edge("narrative_segmentation","prompt_generator")

    builder.add_edge("prompt_generator","image_generation")
    builder.add_edge("image_generation","img_gen_using_stable_diff")
    builder.add_edge("image_generation", "img_gen_using_flux")
    builder.add_edge("image_generation", "img_gen_using_glm")

    builder.add_edge("img_gen_using_stable_diff","image_evaluator")
    builder.add_edge("img_gen_using_flux", "image_evaluator")
    builder.add_edge("img_gen_using_glm", "image_evaluator")

    builder.add_edge("image_evaluator","image_chooser")

    builder.add_conditional_edges(
        "image_chooser",
        DecidingGeneration,
        {
            "generation completed":END,
            "generation not completed":"image_generation"
        }
    )

    graph=builder.compile()

    try:
        if os.path.exists("visual_creating_agent_graph.png"):
            pass

        else:
            img = graph.get_graph().draw_mermaid_png()
            with open("visual_creating_agent_graph.png", "wb") as file:
                file.write(img)


    except Exception as e:
        print(e)

    return graph


if __name__=="__main__":
    BuildVisualCreatingAgent()






