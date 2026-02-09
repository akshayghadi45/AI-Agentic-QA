import json
from llm.groq_client import GroqClient

class TestCaseAgent:
    def __init__(self):
        self.llm = GroqClient()

    def run(self, requirement_output: dict) -> list:
        prompt = f"""
            SYSTEM:
            You are a JSON generator and nothing else.
            You MUST return ONLY valid JSON.
            Do NOT include markdown, code fences, comments, or explanations.
            Do NOT include any text outside the JSON.
            If you cannot generate the output, return an empty JSON array [].

            USER:
            You are a senior QA automation architect.

            Using the following requirement analysis, generate detailed test cases.

            OUTPUT FORMAT RULES (MANDATORY):
            - Return a JSON ARRAY only
            - Each array element MUST be an object with EXACTLY these fields:
            - id (number)
            - scenario (string)
            - priority ("High" | "Medium" | "Low")
            - preconditions (array of strings)
            - steps (array of strings)
            - expected_result (string)

            DO NOT add extra fields.
            DO NOT add explanations.
            DO NOT wrap the response in ``` or ```json.

            Requirement Analysis:
            {json.dumps(requirement_output, indent=2)}
            """

        response = self.llm.chat(prompt)

        # try:
        #     return json.loads(response)
        # except json.JSONDecodeError:
        #     raise ValueError(f"Invalid JSON from TestCaseAgent:\n{response}")
        return response
