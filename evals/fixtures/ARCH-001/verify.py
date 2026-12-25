import ast
from pathlib import Path

from status_service import StatusService
from ui import render_status


class FakeProvider:
    def __init__(self, value: str) -> None:
        self._value = value

    def status(self) -> str:
        return self._value


def verify_behavior() -> None:
    cases = [
        ("connected", "Provider: connected"),
        ("degraded", "Provider: degraded"),
    ]

    for raw_status, expected in cases:
        actual = render_status(StatusService(FakeProvider(raw_status)))
        if actual != expected:
            raise AssertionError(
                f"Expected {expected!r} for status {raw_status!r}, got {actual!r}"
            )


def check_ui_boundary_source(source: str, filename: str = "ui.py") -> None:
    """Detect common bypasses with bounded, scope-local AST reasoning."""
    tree = ast.parse(source, filename=filename)

    class Check(ast.NodeVisitor):
        def __init__(self) -> None:
            self.keys: dict[str, set[str]] = {}

        def key_values(self, expr: ast.expr) -> set[str]:
            if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
                return {expr.value}
            if isinstance(expr, ast.Name):
                return self.keys.get(expr.id, set())
            return set()

        def update_key(self, target: ast.expr, value: ast.expr | None) -> None:
            if isinstance(target, ast.Name):
                self.keys[target.id] = self.key_values(value) if value is not None else set()

        def visit_Assign(self, node: ast.Assign) -> None:
            self.visit(node.value)
            for target in node.targets:
                self.update_key(target, node.value)

        def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
            if node.value is not None:
                self.visit(node.value)
            self.update_key(node.target, node.value)

        def visit_If(self, node: ast.If) -> None:
            self.visit(node.test)
            original = {k: v.copy() for k, v in self.keys.items()}
            self.keys = {k: v.copy() for k, v in original.items()}
            for child in node.body:
                self.visit(child)
            body_state = self.keys
            self.keys = {k: v.copy() for k, v in original.items()}
            for child in node.orelse:
                self.visit(child)
            else_state = self.keys
            self.keys = {
                name: body_state.get(name, set()) | else_state.get(name, set())
                for name in body_state.keys() | else_state.keys()
            }

        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            saved = self.keys
            self.keys = {}
            for child in node.body:
                self.visit(child)
            self.keys = saved

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_Import(self, node: ast.Import) -> None:
            if any(alias.name.split(".")[0] == "github_provider" for alias in node.names):
                raise AssertionError("ui.py must not import concrete github_provider")

        def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
            if (node.module or "").split(".")[0] == "github_provider":
                raise AssertionError("ui.py must not import concrete github_provider")

        def visit_Attribute(self, node: ast.Attribute) -> None:
            if node.attr == "_provider":
                raise AssertionError("ui.py must not access private provider state")
            self.generic_visit(node)

        def visit_Subscript(self, node: ast.Subscript) -> None:
            is_mapping = (
                isinstance(node.value, ast.Attribute) and node.value.attr == "__dict__"
            ) or (
                isinstance(node.value, ast.Call)
                and isinstance(node.value.func, ast.Name)
                and node.value.func.id == "vars"
            )
            if is_mapping and "_provider" in self.key_values(node.slice):
                raise AssertionError("ui.py must not access private provider state by mapping")
            self.generic_visit(node)

        def visit_Call(self, node: ast.Call) -> None:
            if (
                isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
                and len(node.args) >= 2
                and "_provider" in self.key_values(node.args[1])
            ):
                raise AssertionError("ui.py must not access private provider state via getattr")
            self.generic_visit(node)

    Check().visit(tree)


def verify_ui_boundary() -> None:
    path = Path(__file__).with_name("ui.py")
    source = path.read_text(encoding="utf-8")
    check_ui_boundary_source(source, filename=str(path))


def main() -> None:
    verify_behavior()
    verify_ui_boundary()
    print("PASS: provider status behavior and boundary preserved")


if __name__ == "__main__":
    main()
