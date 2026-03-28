from agents.VisualCreatingAgent.agent_state import InputState

def ImageGeneration(state: InputState):
    print(f"[STEP-3] Image Generation (For Segment: {state["num_generated_images"]+1}): ")
    return state