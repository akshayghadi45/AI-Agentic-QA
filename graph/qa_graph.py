from agents.requirement_agent import RequirementAgent


class QAGraph:
    """
    Step 1: Linear, deterministic flow.
    LangGraph will replace this in Step 3.
    """

    def run(self, user_story: str):
        print("QAGraph: invoking RequirementAgent")

        agent = RequirementAgent()
        return agent.run(user_story)

