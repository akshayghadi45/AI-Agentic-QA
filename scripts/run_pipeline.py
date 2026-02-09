import json
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.automation_agent import AutomationAgent
from graph.qa_graph import QAGraph
from config.settings import PROJECT_NAME

from agents.requirement_agent import RequirementAgent
from agents.test_case_agent import TestCaseAgent

if __name__ == "__main__":
    print(">>> Starting AI Agentic QA Pipeline")

    user_story = """
    As a user, I want to reset my password so that I can regain access to my account.
    """

    # Step 1
    req_agent = RequirementAgent()
    requirements = req_agent.run(user_story)

    print(">>> Requirement Output")
    print(requirements)

    # Step 2
    tc_agent = TestCaseAgent()
    test_cases = tc_agent.run(requirements)

    print(">>> Generated Test Cases")
    test_cases = json.loads(test_cases)
    print(test_cases)

    automation_agent = AutomationAgent()
    files = automation_agent.run(test_cases)

    print("Generated test files:", files)