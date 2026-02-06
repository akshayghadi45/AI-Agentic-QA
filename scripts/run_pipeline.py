import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from graph.qa_graph import QAGraph
from config.settings import PROJECT_NAME

from agents.requirement_agent import RequirementAgent

if __name__ == "__main__":
    print(">>> Starting AI Agentic QA Pipeline")

    user_story = """
    As a user, I want to reset my password so that I can regain access to my account.
    """

    agent = RequirementAgent()
    output = agent.run(user_story)

    print(">>> Requirement Analysis Result")
    print(output)