#!/usr/bin/env python3
"""Fail if any @frappe.whitelist() function has an argument without a type annotation.

Frappe validates the types of annotated arguments of whitelisted methods at call time,
so a missing annotation means unvalidated user input. This check keeps every API
endpoint in the app fully annotated.

Usage: python .github/scripts/check_whitelist_annotations.py [path ...]
"""

import ast
import sys
from pathlib import Path

IGNORED_ARGS = {"self", "cls"}


def _is_whitelist_decorator(node: ast.expr) -> bool:
	target = node.func if isinstance(node, ast.Call) else node
	if isinstance(target, ast.Attribute):
		return target.attr == "whitelist"
	if isinstance(target, ast.Name):
		return target.id == "whitelist"
	return False


def find_violations(path: Path) -> list[str]:
	tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
	violations = []
	for node in ast.walk(tree):
		if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
			continue
		if not any(_is_whitelist_decorator(d) for d in node.decorator_list):
			continue
		args = node.args
		all_args = [*args.posonlyargs, *args.args, *args.kwonlyargs]
		if args.vararg:
			all_args.append(args.vararg)
		if args.kwarg:
			all_args.append(args.kwarg)
		for arg in all_args:
			if arg.arg in IGNORED_ARGS:
				continue
			if arg.annotation is None:
				violations.append(
					f"{path}:{node.lineno}: whitelisted function '{node.name}' "
					f"has unannotated argument '{arg.arg}'"
				)
	return violations


def main(argv: list[str]) -> int:
	roots = [Path(p) for p in argv] or [Path("daily_companion")]
	files = [f for root in roots for f in ([root] if root.is_file() else root.rglob("*.py"))]
	violations = [v for f in sorted(files) for v in find_violations(f)]
	for v in violations:
		print(v)
	if violations:
		print(f"\n{len(violations)} unannotated whitelisted argument(s) found.")
		return 1
	print(f"OK: checked {len(files)} file(s), all whitelisted functions are fully annotated.")
	return 0


if __name__ == "__main__":
	sys.exit(main(sys.argv[1:]))
