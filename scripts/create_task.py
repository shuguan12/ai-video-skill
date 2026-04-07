#!/usr/bin/env python3
"""创建视频生成任务：POST /api/v1/tasks"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_post


def main():
    parser = argparse.ArgumentParser(description="创建 AI 视频生成任务")
    parser.add_argument("topic", help="视频主题")
    parser.add_argument("--script", help="视频脚本/文案（可选）")
    parser.add_argument("--asset-keys", nargs="+", help="已上传素材的 key 列表")
    parser.add_argument("--scene-count", type=int, default=4, help="场景数量（2-8，默认 4）")
    parser.add_argument("--language", default="zh", choices=["zh", "en"], help="语言（默认 zh）")
    args = parser.parse_args()

    body = {
        "topic": args.topic,
        "style": {"scene_count": args.scene_count, "language": args.language},
    }
    if args.script:
        body["script"] = args.script
    if args.asset_keys:
        body["asset_keys"] = args.asset_keys

    result = api_post("/api/v1/tasks", body)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
