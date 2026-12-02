import shutil
from pathlib import Path


def reset_workspace(template: Path, workspace: Path) -> None:
	"""Wipe the workspace and copy a fresh one from template."""
	if workspace.exists():
		shutil.rmtree(workspace)
	shutil.copytree(template, workspace,
ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
