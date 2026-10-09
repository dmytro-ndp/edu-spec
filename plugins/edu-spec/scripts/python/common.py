"""Shared path and template helpers for the Edu.Spec workflow scripts.

Self-contained: no dependency on the ``specify`` CLI. Templates are resolved
from the consuming repository first, then from this plugin's bundled copies.
"""
from __future__ import annotations
import json, os
from dataclasses import dataclass
from pathlib import Path

def find_repo_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    while True:
        if (current / ".specify").is_dir(): return current
        if current == current.parent: raise RuntimeError("No Spec Kit project found (missing .specify directory)")
        current = current.parent

def _read_json(path: Path) -> dict[str, object]:
    try: value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError): return {}
    return value if isinstance(value, dict) else {}

@dataclass(frozen=True)
class FeaturePaths:
    repo_root: Path; branch: str; feature_dir: Path; feature_spec: Path; impl_plan: Path
    tasks: Path; research: Path; data_model: Path; quickstart: Path; contracts_dir: Path

def _feature_spec(feature: Path) -> Path:
    """``specification.md``; editions created before the rename may still hold ``spec.md``."""
    current, legacy = feature / "specification.md", feature / "spec.md"
    return legacy if not current.exists() and legacy.is_file() else current

def get_feature_paths() -> FeaturePaths:
    root = find_repo_root()
    configured = os.environ.get("SPECIFY_FEATURE_DIRECTORY", "") or str(_read_json(root / ".specify/feature.json").get("feature_directory", ""))
    if not configured: raise RuntimeError(f"Feature directory not found. Run {command_name('specify')} or set SPECIFY_FEATURE_DIRECTORY.")
    feature = Path(configured); feature = (root / feature).resolve() if not feature.is_absolute() else feature.resolve()
    return FeaturePaths(root, os.environ.get("SPECIFY_FEATURE", "") or feature.name, feature, _feature_spec(feature), feature / "plan.md", feature / "tasks.md", feature / "research.md", feature / "data-model.md", feature / "quickstart.md", feature / "contracts")

def available_docs(paths: FeaturePaths, include_tasks: bool = False) -> list[str]:
    result = [label for path, label in ((paths.research,"research.md"),(paths.data_model,"data-model.md"),(paths.quickstart,"quickstart.md")) if path.is_file()]
    if paths.contracts_dir.is_dir() and any(paths.contracts_dir.iterdir()): result.append("contracts/")
    if include_tasks and paths.tasks.is_file(): result.append("tasks.md")
    return result

PLUGIN_ROOT = Path(__file__).resolve().parents[2]

def resolve_template(root: Path, name: str) -> Path:
    """Consuming repository overrides win; otherwise use the plugin's bundled copy."""
    local = root / ".specify/templates" / f"{name}.md"
    if local.is_file(): return local
    bundled = PLUGIN_ROOT / "templates" / f"{name}.md"
    if bundled.is_file(): return bundled
    raise RuntimeError(f"Could not resolve required template {name!r}: neither {local} nor {bundled} exists")

def command_name(name: str, root: Path | None = None) -> str:
    """Invocation shown to the user. ``root`` is accepted for call-site compatibility."""
    return f"/edu-spec:{name}"
