
import unittest

from smartflow import Workflow


class TestSmartFlow(unittest.TestCase):

    def test_workflow_success(self):
        workflow = Workflow("Test")
        workflow.add_step("uppercase", lambda text: text.upper())

        result = workflow.run("hello")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["result"], "HELLO")

    def test_multiple_steps(self):
        workflow = Workflow("Multiple steps")
        workflow.add_step("clean", lambda text: text.strip())
        workflow.add_step("uppercase", lambda text: text.upper())

        result = workflow.run("  smartflow  ")

        self.assertEqual(result["result"], "SMARTFLOW")

    def test_workflow_error(self):
        workflow = Workflow("Error test")
        workflow.add_step(
            "failure",
            lambda data: 1 / 0
        )

        result = workflow.run()

        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["history"][0]["status"], "error")


if __name__ == "__main__":
    unittest.main()
