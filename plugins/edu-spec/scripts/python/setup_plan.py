#!/usr/bin/env python3
"""Create an edition plan from the active plan template and report its paths."""
import argparse, json, shutil, sys
from common import get_feature_paths, resolve_template
def main() -> int:
    parser=argparse.ArgumentParser(); parser.add_argument("--json",action="store_true"); args=parser.parse_args()
    try:
        paths=get_feature_paths(); paths.feature_dir.mkdir(parents=True,exist_ok=True)
        if not paths.impl_plan.exists(): shutil.copyfile(resolve_template(paths.repo_root,"plan-template"),paths.impl_plan)
    except (OSError,RuntimeError) as exc: print(f"ERROR: {exc}",file=sys.stderr); return 1
    payload={"FEATURE_SPEC":str(paths.feature_spec),"IMPL_PLAN":str(paths.impl_plan),"SPECS_DIR":str(paths.feature_dir),"BRANCH":paths.branch}
    print(json.dumps(payload,ensure_ascii=False,separators=(",",":")) if args.json else "\n".join(f"{k}: {v}" for k,v in payload.items())); return 0
if __name__ == "__main__": raise SystemExit(main())
