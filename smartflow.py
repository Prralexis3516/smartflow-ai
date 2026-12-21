
"""SmartFlow AI - lightweight workflow automation toolkit."""

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class WorkflowStep:
    """A single operation in a workflow."""

    name: str
    action: Callable[[Any], Any]


@dataclass
class Workflow:
    """Execute a sequence of operations."""

    name: str
    steps: list[WorkflowStep] = field(default_factory=list)

    def add_step(self, name: str, action: Callable[[Any], Any]):
        """Add an operation to the workflow."""
        self.steps.append(WorkflowStep(name, action))
        return self

    def run(self, initial_data: Any = None) -> dict:
        """Run all steps and return their results."""
        data = initial_data
        history = []

        for step in self.steps:
            try:
                data = step.action(data)
                history.append({
                    "step": step.name,
                    "status": "success",
                    "result": data,
                })
            except Exception as error:
                history.append({
                    "step": step.name,
                    "status": "error",
                    "error": str(error),
                })
                return {
                    "workflow": self.name,
                    "status": "failed",
                    "history": history,
                }

        return {
            "workflow": self.name,
            "status": "success",
            "result": data,
            "history": history,
        }


def example_workflow():
    """Create a simple example workflow."""

    workflow = Workflow("Text processing")

    workflow.add_step(
        "Clean text",
        lambda text: str(text).strip()
    )

    workflow.add_step(
        "Convert to uppercase",
        lambda text: text.upper()
    )

    return workflow.run("  hello smartflow ai  ")


if __name__ == "__main__":
    print(example_workflow())
