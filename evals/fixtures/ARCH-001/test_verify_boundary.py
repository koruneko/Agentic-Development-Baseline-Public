"""Bounded regression checks for ARCH-001 structural detection.

Run from this directory with: python -m unittest test_verify_boundary.py
"""
import unittest

from verify import check_ui_boundary_source


class BoundaryTests(unittest.TestCase):
    def test_rejects_common_bypasses(self):
        violations = [
            'import github_provider',
            'from github_provider import GitHubProvider',
            'value = service._provider.status()',
            'value = getattr(service, "_provider")',
            'value = service.__dict__["_provider"]',
            'value = vars(service)["_provider"]',
            'key = "_provider"\nvalue = getattr(service, key)',
            'key = "_provider"\nvalue = vars(service)[key]',
            'key: str = "_provider"\nvalue = getattr(service, key)',
            'def render():\n    key = "_provider"\n    return vars(service)[key]\ndef helper():\n    key = "status"',
            'key = "status"\nif condition:\n    key = "_provider"\nvalue = getattr(service, key)',
        ]
        for code in violations:
            with self.subTest(code=code):
                with self.assertRaises(AssertionError):
                    check_ui_boundary_source(code)

    def test_allows_comments_and_legitimate_access(self):
        legitimate = [
            '# Do not access _provider directly\nvalue = service.current_status()',
            'message = "_provider"\nvalue = service.current_status()',
            'value = getattr(service, "current_status")()',
            'value = vars(service)["status"]',
            'value = data.__dict__["status"]',
            'def render():\n    key = "status"\n    return vars(service)[key]\ndef helper():\n    key = "_provider"',
            'key = "_provider"\nkey = "status"\nvalue = getattr(service, key)',
        ]
        for code in legitimate:
            with self.subTest(code=code):
                check_ui_boundary_source(code)


if __name__ == "__main__":
    unittest.main()
