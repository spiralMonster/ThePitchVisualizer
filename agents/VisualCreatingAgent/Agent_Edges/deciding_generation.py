from agents.VisualCreatingAgent.agent_state import InputState

def DecidingGeneration(state: InputState):
    num_segments=len(state["segments"])
    num_generated_images=state["num_generated_images"]

    if num_segments==num_generated_images:
        return "generation completed"

    else:
        return "generation not completed"