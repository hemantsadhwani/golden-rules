"""Build the code map of a Python project, and check its size limits.

The map is one Markdown file: every module, what it is, how big it is and which
project modules it uses. Run it after every change. It reads the code only; it
never imports or runs it. Standard library only.

    python code_map.py <project>                    write <project>/docs/CODEMAP.md
    python code_map.py <project> --check            fail if a function or module got worse
    python code_map.py <project> --write-baseline   accept today's sizes as the starting point
"""
from __future__ import annotations

import argparse
import ast
import json
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

SKIP_FOLDERS = {".git", ".venv", "venv", "node_modules", "build", "dist", "__pycache__",
                ".terraform", ".cache", ".mypy_cache", ".ruff_cache", ".pytest_cache"}
MAP_FILE = "docs/CODEMAP.md"
BASELINE_FILE = "docs/codemap.baseline.json"


@dataclass
class FunctionInfo:
    name: str          # "Class.method" or "outer.inner" for nested ones
    line: int
    length: int


@dataclass
class ModuleInfo:
    path: str          # posix path, relative to the project root
    lines: int
    summary: str       # first line of the module docstring
    functions: list[FunctionInfo] = field(default_factory=list)
    uses: set[str] = field(default_factory=set)   # top-level project packages it imports


def find_python_files(root: Path) -> list[Path]:
    """Every .py file in the project: the files git tracks, else every file on disk.

    Reading only tracked files makes the map the same on a laptop and in CI.
    Sorting by the posix path string makes the order the same on Windows and Linux.
    """
    tracked = tracked_python_files(root)
    candidates = tracked or list(root.rglob("*.py"))   # nothing tracked yet: read the disk
    found = [path for path in candidates if not in_skipped_folder(path.relative_to(root))]
    return sorted(found, key=lambda path: path.relative_to(root).as_posix())


def tracked_python_files(root: Path) -> list[Path] | None:
    """The .py files git tracks under root, or None when root is not in a git work tree."""
    try:
        result = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.py"],
                                capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    names = result.stdout.decode("utf-8").split("\0")
    return [root / name for name in names if name and (root / name).is_file()]


def in_skipped_folder(relative: Path) -> bool:
    """True when the file sits in a virtual environment, cache or build folder."""
    return any(folder in SKIP_FOLDERS or folder.startswith(".venv") or folder.endswith(".egg-info")
               for folder in relative.parts[:-1])


def collect_functions(tree: ast.AST, prefix: str = "") -> list[FunctionInfo]:
    """Every function and method in the tree, nested ones included, with its length."""
    functions = []
    for node in ast.iter_child_nodes(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            name = prefix + node.name
            length = (node.end_lineno or node.lineno) - node.lineno + 1
            functions.append(FunctionInfo(name, node.lineno, length))
            functions.extend(collect_functions(node, name + "."))
        elif isinstance(node, ast.ClassDef):
            functions.extend(collect_functions(node, prefix + node.name + "."))
        else:
            functions.extend(collect_functions(node, prefix))
    return functions


def imported_packages(tree: ast.AST) -> set[str]:
    """The first name of every absolute import in the module, e.g. "os" or "forecasting"."""
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names


def read_module(path: Path, root: Path) -> ModuleInfo | None:
    """Parse one file. A file that does not parse is reported and left out."""
    text = path.read_text(encoding="utf-8", errors="replace")
    relative = path.relative_to(root).as_posix()
    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        print(f"skipped {relative}: {error.msg} (line {error.lineno})", file=sys.stderr)
        return None
    docstring = ast.get_docstring(tree) or ""
    summary = docstring.strip().splitlines()[0] if docstring.strip() else ""
    return ModuleInfo(path=relative, lines=text.count("\n") + 1, summary=summary,
                      functions=collect_functions(tree), uses=imported_packages(tree))


def read_project(root: Path) -> list[ModuleInfo]:
    """Read every module, then keep only the imports that point inside the project."""
    modules = [m for m in (read_module(p, root) for p in find_python_files(root)) if m]
    project_packages = {m.path.split("/")[0].removesuffix(".py") for m in modules}
    for module in modules:
        own_package = module.path.split("/")[0].removesuffix(".py")
        module.uses = (module.uses & project_packages) - {own_package}
    return modules


def is_test(path: str) -> bool:
    name = path.rsplit("/", 1)[-1]
    return "tests/" in path or name.startswith("test_") or name == "conftest.py"


def find_offenders(modules: list[ModuleInfo], max_function: int, max_module: int) -> dict[str, int]:
    """Functions and modules over the limits, as {"path::name": lines}. Tests are exempt."""
    offenders = {}
    for module in modules:
        if is_test(module.path):
            continue
        if module.lines > max_module:
            offenders[module.path] = module.lines
        for function in module.functions:
            if function.length > max_function:
                offenders[f"{module.path}::{function.name}"] = function.length
    return offenders


def render_map(modules: list[ModuleInfo], offenders: dict[str, int],
               max_function: int, max_module: int) -> str:
    """The whole map as Markdown. No date in it, so an unchanged project gives the same file."""
    code = [m for m in modules if not is_test(m.path)]
    out = ["# Code map", "",
           "Generated by `code_map.py`. Do not edit by hand; run the script after a change.", "",
           "## Size", "",
           "| Modules | Lines | Functions | Test files |", "|---|---|---|---|",
           f"| {len(code)} | {sum(m.lines for m in code):,} | {sum(len(m.functions) for m in code):,}"
           f" | {len(modules) - len(code)} |", ""]
    out += render_offenders(offenders, max_function, max_module)
    out += render_modules(code)
    return "\n".join(out) + "\n"


def render_offenders(offenders: dict[str, int], max_function: int, max_module: int) -> list[str]:
    title = f"## Over the limits (function {max_function} lines, module {max_module} lines)"
    if not offenders:
        return [title, "", "Nothing is over the limits.", ""]
    rows = sorted(offenders.items(), key=lambda item: (-item[1], item[0]))
    lines = [title, "", "| Where | Lines |", "|---|---|"]
    lines += [f"| `{where}` | {size} |" for where, size in rows]
    return lines + [""]


def render_modules(code: list[ModuleInfo]) -> list[str]:
    """One table per top-level folder: module, size, what it is, what it uses."""
    lines = ["## Modules", ""]
    by_folder: dict[str, list[ModuleInfo]] = {}
    for module in code:
        folder = module.path.rsplit("/", 1)[0] if "/" in module.path else "(root)"
        by_folder.setdefault(folder, []).append(module)
    for folder in sorted(by_folder):
        lines += [f"### {folder}", "", "| Module | Lines | What it is | Uses |", "|---|---|---|---|"]
        for module in by_folder[folder]:
            name = module.path.rsplit("/", 1)[-1]
            summary = module.summary.replace("|", "\\|") or "(no docstring)"
            uses = ", ".join(sorted(module.uses)) or "-"
            lines.append(f"| `{name}` | {module.lines} | {summary} | {uses} |")
        lines.append("")
    return lines


def compare_to_baseline(offenders: dict[str, int], baseline: dict[str, int]) -> list[str]:
    """What got worse: a new offender, or an old one that grew."""
    problems = []
    for where, size in sorted(offenders.items()):
        accepted = baseline.get(where)
        if accepted is None:
            problems.append(f"NEW   {where}: {size} lines")
        elif size > accepted:
            problems.append(f"GREW  {where}: {accepted} -> {size} lines")
    return problems


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("project", type=Path, help="the project's root folder")
    parser.add_argument("--out", type=Path, help=f"where to write the map (default <project>/{MAP_FILE})")
    parser.add_argument("--baseline", type=Path, help=f"default <project>/{BASELINE_FILE}")
    parser.add_argument("--max-function", type=int, default=50)
    parser.add_argument("--max-module", type=int, default=400)
    parser.add_argument("--check", action="store_true", help="fail if anything got worse than the baseline")
    parser.add_argument("--write-baseline", action="store_true", help="accept today's sizes")
    return parser.parse_args()


def main() -> int:
    args = parse_arguments()
    root = args.project.resolve()
    modules = read_project(root)
    offenders = find_offenders(modules, args.max_function, args.max_module)
    baseline_path = args.baseline or root / BASELINE_FILE

    if args.write_baseline:
        baseline_path.parent.mkdir(parents=True, exist_ok=True)
        baseline_path.write_text(json.dumps(offenders, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"baseline: {len(offenders)} accepted in {baseline_path}")
        return 0

    out_path = args.out or root / MAP_FILE
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_map(modules, offenders, args.max_function, args.max_module), encoding="utf-8")
    print(f"map: {len(modules)} files, {len(offenders)} over the limits -> {out_path}")

    if not args.check:
        return 0
    baseline = json.loads(baseline_path.read_text(encoding="utf-8")) if baseline_path.exists() else {}
    problems = compare_to_baseline(offenders, baseline)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
