#!/usr/bin/env python3
"""下载渲染完成的视频：GET /files/{task_id}/video.mp4"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(__file__))
from _common import API_BASE, API_KEY, api_get


def main():
    parser = argparse.ArgumentParser(description="下载渲染完成的视频文件")
    parser.add_argument("task_id", help="任务 ID")
    parser.add_argument("--output-dir", default=os.path.expanduser("~/Downloads"), help="输出目录（默认 ~/Downloads）")
    parser.add_argument("--filename", default="video.mp4", help="输出文件名（默认 video.mp4）")
    args = parser.parse_args()

    # Check task status
    task = api_get(f"/api/v1/tasks/{args.task_id}")
    if task.get("status") != "completed":
        print(f"错误：任务尚未完成，当前状态: {task.get('status')}", file=sys.stderr)
        if task.get("error"):
            print(f"错误详情: {task['error']}", file=sys.stderr)
        sys.exit(1)

    video_url = task.get("video_url")
    if not video_url:
        print("错误：任务已完成但无视频 URL", file=sys.stderr)
        sys.exit(1)

    # Download video
    url = f"{API_BASE}{video_url}"
    os.makedirs(args.output_dir, exist_ok=True)
    output_path = os.path.join(args.output_dir, args.filename)

    try:
        urllib.request.urlretrieve(url, output_path)
    except urllib.error.URLError as e:
        print(f"下载失败: {e.reason}", file=sys.stderr)
        sys.exit(1)

    size = os.path.getsize(output_path)
    result = {"path": os.path.abspath(output_path), "size": size}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
