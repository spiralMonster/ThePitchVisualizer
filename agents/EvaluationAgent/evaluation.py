from agents.EvaluationAgent.build_evaluation_agent import BuildEvalAgent

def evaluate(input_state:dict)->dict:
    graph=BuildEvalAgent()

    result=graph.invoke(input_state)

    return result