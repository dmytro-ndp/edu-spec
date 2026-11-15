#!/usr/bin/env python3
"""Validate an edition before task generation and resolve the task template."""
import argparse, json, sys
from common import available_docs, command_name, get_feature_paths, resolve_template
def main() -> int:
    parser=argparse.ArgumentParser(); parser.add_argument("--json",action="store_true"); args=parser.parse_args()
    try:
        paths=get_feature_paths()
        if not paths.impl_plan.is_file(): raise RuntimeError(f"plan.md not found; run {command_name('plan',paths.repo_root)} first")
        if not paths.feature_spec.is_file(): raise RuntimeError(f"specification.md not found; run {command_name('specify',paths.repo_root)} first")
        template=resolve_template(paths.repo_root,"tasks-template")
    except RuntimeError as exc: print(f"ERROR: {exc}",file=sys.stderr); return 1
    payload={"FEATURE_DIR":str(paths.feature_dir),"AVAILABLE_DOCS":available_docs(paths),"TASKS_TEMPLATE":str(template)}
    print(json.dumps(payload,ensure_ascii=False,separators=(",",":")) if args.json else "\n".join(f"{k}: {v}" for k,v in payload.items())); return 0
if __name__ == "__main__": raise SystemExit(main())
