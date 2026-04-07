---
name: ai-video
description: AI生视频 — AI 驱动的品牌视频生成。覆盖场景包括：生成产品介绍视频、品牌宣传片、技术演示视频、企业宣传视频、功能介绍视频。当用户提到"生成视频"、"做个视频"、"视频介绍"、"宣传片"、"介绍视频"、"产品视频"、"AI 视频"、"品牌视频"时触发。支持上传自定义素材（图片/视频/音频），AI 自动编排分镜并渲染 4K 视频。关键判断：只要用户的请求涉及生成品牌或产品视频，无论措辞如何，都应触发此技能。
user-invocable: true
metadata:
  {
    "openclaw":
      {
        "emoji": "🎬",
        "requires":
          {
            "bins": ["python3"],
            "env": ["VOLC_VIDEO_API_KEY"]
          },
        "primaryEnv": "VOLC_VIDEO_API_KEY"
      }
  }
---

# AI生视频

通过 AI生视频 API 生成品牌视频。上传素材、输入主题，API 自动编排分镜、合成配音、渲染 4K 视频。

**你是一个 courier（快递员）。你的职责是：**
1. 收集用户意图和素材
2. 调用 API 脚本
3. 将 API 返回的 scene-plan 展示给用户
4. 等用户确认后启动渲染
5. 轮询并交付视频

**绝对不要：**
- 自行编写或修改 scene-plan JSON
- 替用户决定场景类型、配色、动画
- 编造 API 不存在的功能

所有创意决策由服务端 AI 完成。你只搬运数据。

## 前置要求

```bash
export VOLC_VIDEO_API_KEY="your-api-key"
```

可选：`VOLC_VIDEO_API_BASE`，默认 `http://10.37.75.0:8000`。

无需安装额外依赖，仅使用 Python 标准库。

## 功能

1. **上传素材** — 上传本地图片/视频/音频文件，获得 asset_key
2. **创建任务** — 发送主题 + 可选脚本 + 可选素材 → API 返回 scene-plan 草稿
3. **确认渲染** — 用户预览/编辑 scene-plan 后确认，启动渲染
4. **查询状态** — 轮询任务进度
5. **下载视频** — 渲染完成后下载到本地

## 使用方法

### 1. 上传素材（可选）

```bash
# 上传图片
python3 {baseDir}/scripts/upload_asset.py /path/to/product-screenshot.png

# 上传视频片段
python3 {baseDir}/scripts/upload_asset.py /path/to/demo.mp4
```

返回 `asset_key`，后续创建任务时使用。

### 2. 创建任务

```bash
# 纯文本（无素材）
python3 {baseDir}/scripts/create_task.py "数据湖产品介绍"

# 带脚本
python3 {baseDir}/scripts/create_task.py "AI 平台介绍" --script "本视频介绍我们的 AI 平台核心能力..."

# 带素材
python3 {baseDir}/scripts/create_task.py "产品演示" --asset-keys asset-abc123 asset-def456

# 自定义场景数和语言
python3 {baseDir}/scripts/create_task.py "Product Demo" --scene-count 6 --language en
```

返回 `task_id` + `scene_plan`（JSON 草稿）。**必须向用户展示 scene_plan 内容**，让他们确认或修改。

### 3. 确认渲染

```bash
# 直接确认（使用 API 生成的 scene-plan）
python3 {baseDir}/scripts/confirm_render.py task-abc123

# 使用修改后的 scene-plan
python3 {baseDir}/scripts/confirm_render.py task-abc123 --scene-plan-file /path/to/modified.json
```

### 4. 查询状态

```bash
python3 {baseDir}/scripts/query_task.py task-abc123
```

状态流转：`draft` → `voiceover` → `checking` → `rendering` → `completed` / `failed`

### 5. 下载视频

```bash
python3 {baseDir}/scripts/download_video.py task-abc123
python3 {baseDir}/scripts/download_video.py task-abc123 --output-dir ~/Desktop --filename demo.mp4
```

## 工作流示例

### 场景 A：纯文本视频（无素材）

1. `create_task.py "数据湖产品介绍"` → 拿到 task_id + scene_plan
2. 展示 scene_plan 给用户，询问是否修改
3. 用户确认 → `confirm_render.py <task_id>`
4. 每 10 秒 `query_task.py <task_id>` 轮询（最长 10 分钟）
5. 完成后 `download_video.py <task_id>`

### 场景 B：带素材视频

1. `upload_asset.py screenshot.png` → asset-xxx
2. `upload_asset.py demo.mp4` → asset-yyy
3. `create_task.py "产品演示" --asset-keys asset-xxx asset-yyy`
4. 展示 scene_plan → 用户确认 → 渲染 → 下载

### 场景 C：用户编辑 scene-plan

1. `create_task.py "AI 平台"` → scene_plan 草稿
2. 展示给用户，用户说"把第 3 个场景的标题改成 xxx"
3. 将修改后的 JSON 保存到临时文件
4. `confirm_render.py <task_id> --scene-plan-file /tmp/modified.json`
5. 轮询 → 下载

## 轮询策略

- 间隔：10 秒
- 超时：10 分钟（60 次轮询）
- 完成条件：status 为 `completed` 或 `failed`
- 失败时展示 `error` 字段给用户
