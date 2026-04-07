#!/usr/bin/env python3
"""查询任务状态：GET /api/v1/tasks/{task_id}"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_get


def main():
    parser = argparse.ArgumentParser(description="查询视频生成任务状态")
    parser.add_argument("task_id", help="任务 ID")
    args = parser.parse_args()

    result = api_get(f"/api/v1/tasks/{args.task_id}")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
