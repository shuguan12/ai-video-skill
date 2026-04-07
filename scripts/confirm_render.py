#!/usr/bin/env python3
"""确认渲染：POST /api/v1/tasks/{task_id}/render"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_post


def main():
    parser = argparse.ArgumentParser(description="确认渲染视频（可选：提交修改后的 scene-plan）")
    parser.add_argument("task_id", help="任务 ID")
    parser.add_argument("--scene-plan-file", help="修改后的 scene-plan JSON 文件路径（可选）")
    args = parser.parse_args()

    body = {}
    if args.scene_plan_file:
        with open(args.scene_plan_file, "r", encoding="utf-8") as f:
            body["scene_plan"] = json.load(f)

    result = api_post(f"/api/v1/tasks/{args.task_id}/render", body)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
