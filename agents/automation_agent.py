import os

class AutomationAgent:

    def __init__(self, output_dir="tests/generated"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def run(self, test_cases: list):
        generated_files = []

        for tc in test_cases:
            file_path = self._generate_test(tc)
            generated_files.append(file_path)

        return generated_files

    def _generate_test(self, test_case: dict):
        test_id = test_case["id"]
        scenario = test_case["scenario"]
        steps = test_case["steps"]

        file_name = f"test_{str(test_id).lower()}.py"
        file_path = os.path.join(self.output_dir, file_name)

        with open(file_path, "w") as f:
            f.write(self._render_test(test_id, scenario, steps))

        return file_path

    def _render_test(self, test_id, scenario, steps):
        lines = [
            "from playwright.sync_api import expect\n",
            "",
            f"def test_{str(test_id).lower()}(page):",
            f"    \"\"\"{scenario}\"\"\"",
            ""
        ]

        for step in steps:
            lines.append(self._step_to_code(step))

        return "\n".join(lines)

    def _step_to_code(self, step: str) -> str:
        step_lower = step.lower()

        if "navigate" in step_lower:
            return "    page.goto(BASE_URL)  # TODO: define URL"

        if "click" in step_lower:
            return "    page.click(\"TODO_SELECTOR\")"

        if "enter" in step_lower or "fill" in step_lower:
            return "    page.fill(\"TODO_INPUT\", \"TODO_VALUE\")"

        if "verify" in step_lower or "expect" in step_lower:
            return "    expect(page.locator(\"TODO_LOCATOR\")).to_be_visible()"

        return f"    # TODO: {step}"
