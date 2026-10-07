#!/usr/bin/env python3
"""Resolve the active epic and validate Spec Kit prerequisites."""
import argparse, json, sys
from common import available_docs, command_name, get_feature_paths

def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr); raise SystemExit(1)

def main() -> int:
    parser=argparse.ArgumentParser(); parser.add_argument("--json",action="store_true"); parser.add_argument("--require-tasks",action="store_true"); parser.add_argument("--include-tasks",action="store_true"); parser.add_argument("--paths-only",action="store_true"); args=parser.parse_args()
    try: paths=get_feature_paths()
    except RuntimeError as exc: fail(str(exc))
    if args.paths_only:
        payload={"REPO_ROOT":str(paths.repo_root),"BRANCH":paths.branch,"FEATURE_DIR":str(paths.feature_dir),"FEATURE_SPEC":str(paths.feature_spec),"IMPL_PLAN":str(paths.impl_plan),"TASKS":str(paths.tasks)}
    else:
        if not paths.feature_dir.is_dir(): fail(f"Feature directory not found: {paths.feature_dir}")
        if not paths.impl_plan.is_file(): fail(f"plan.md not found; run {command_name('design',paths.repo_root)} first")
        if args.require_tasks and not paths.tasks.is_file(): fail(f"tasks.md not found; run {command_name('tasks',paths.repo_root)} first")
        payload={"FEATURE_DIR":str(paths.feature_dir),"AVAILABLE_DOCS":available_docs(paths,args.include_tasks)}
    print(json.dumps(payload,ensure_ascii=False,separators=(",",":")) if args.json else "\n".join(f"{k}: {v}" for k,v in payload.items())); return 0
if __name__ == "__main__": raise SystemExit(main())
