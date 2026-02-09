import json
import re
from urllib import response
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
        I want you to act as a json generator for QA and should strictly return a json. 
        Analyze the following user story and extract QA-relevant details.
        Return STRICT JSON with the following fields:
        - features
        - acceptance_criteria
        - test_scenarios

        User Story:
        {user_story}
        """


        response = self.llm.chat(prompt)
        # Remove markdown code fences
        response = re.sub(r"^```(?:json)?\s*|\s*```$", "", response.strip())

        # print("**********************************RAW RESPONSE:**********************************")
        # print(response)
        # print(type(response))
        # print("**********************************RAW RESPONSE:**********************************")


        # try:
        #     return json.loads(response)
        # except json.JSONDecodeError:
        #     print("Failed to parse JSON. Returning raw response for debugging.")
        #     return response
        #     # raise ValueError(f"LLM returned invalid JSON: Response was not in JSON format")
        
        return response
