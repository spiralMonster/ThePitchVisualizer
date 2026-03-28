import os
from langgraph.graph import StateGraph,START,END
from agents.EvaluationAgent.agent_state import OverallState,InputState,OutputState
from agents.EvaluationAgent.Agent_Nodes.compute_text_image_similarity import TextImageSimilarityComputer
from agents.EvaluationAgent.Agent_Nodes.consistency_checker import ConsistencyChecker

def BuildEvalAgent():
    builder=StateGraph(OverallState,input_schema=InputState,output_schema=OutputState)

    builder.add_node("text_image_similarity_computer",TextImageSimilarityComputer)
    builder.add_node("consistency_checker",ConsistencyChecker)

    builder.add_edge(START,"text_image_similarity_computer")
    builder.add_edge("text_image_similarity_computer","consistency_checker")
    builder.add_edge("consistency_checker",END)

    graph=builder.compile()

    try:
        if os.path.exists("evaluating_agent_graph.png"):
            pass

        else:
            img = graph.get_graph().draw_mermaid_png()
            with open("evaluating_agent_graph.png", "wb") as file:
                file.write(img)


    except Exception as e:
        print(e)


    return graph


if __name__=="__main__":
    BuildEvalAgent()