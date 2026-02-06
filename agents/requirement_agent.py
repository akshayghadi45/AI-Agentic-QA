import json
from llm.groq_client import GroqClient

class RequirementAgent:
    """
    Step 1: Mocked agent.
    Real LLM logic will be plugged in Step 2.
    """
    def __init__(self):
        self.llm = GroqClient()

    def run(self, user_story: str)->dict:
        print("RequirementAgent: processing user story")
        prompt = f"""
        Analyze the following user story and extract QA-relevant details.

        Return STRICT JSON with keys:
        - features
        - acceptance_criteria
        - test_scenarios

        User Story:
        {user_story}
        """


        response = self.llm.chat(prompt)

        try:
            return json.loads(response)
        except json.JSONDecodeError:
            raise ValueError(f"LLM returned invalid JSON:\n{response}")
