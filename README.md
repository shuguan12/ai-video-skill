# AI生视频 Skill

AI 驱动的品牌视频生成 Skill。输入主题和素材，自动编排分镜、合成配音、渲染 4K 视频。

## 安装

### 方式一：npx skills（推荐）

```bash
npx skills add shuguan12/ai-video-skill
```

### 方式二：手动安装

```bash
git clone https://github.com/shuguan12/ai-video-skill.git ~/.claude/skills/ai-video
```

## 前置要求

1. **API Key** — 联系管理员获取，或在 [AI生视频](http://10.37.75.0:8000) 注册
2. **设置环境变量：**

```bash
# 必填
export VOLC_VIDEO_API_KEY="your-api-key"

# 可选（默认 http://10.37.75.0:8000）
export VOLC_VIDEO_API_BASE="http://your-api-server:8000"
```

3. **Python 3.8+**（无需 pip 依赖，纯标准库）

## 使用

安装后，在 Claude Code 中直接用自然语言触发：

```
帮我做一个数据湖产品的介绍视频
```

```
用这几张截图做个产品演示视频
```

```
Make a product demo video in English
```

### 工作流

Skill 会自动执行以下流程：

1. **上传素材**（可选）— 如果你提供了图片/视频/音频文件
2. **创建任务** — 发送主题给 API，AI 自动编排分镜
3. **预览分镜** — 展示 AI 生成的 scene-plan，你可以修改
4. **确认渲染** — 开始渲染 4K 视频
5. **下载视频** — 渲染完成后下载到本地

### 手动调用脚本

```bash
# 上传素材
python3 ~/.claude/skills/ai-video/scripts/upload_asset.py ~/Desktop/screenshot.png

# 创建任务（返回 scene-plan 草稿）
python3 ~/.claude/skills/ai-video/scripts/create_task.py "数据湖产品介绍"

# 确认渲染
python3 ~/.claude/skills/ai-video/scripts/confirm_render.py task-abc123

# 查询状态
python3 ~/.claude/skills/ai-video/scripts/query_task.py task-abc123

# 下载视频
python3 ~/.claude/skills/ai-video/scripts/download_video.py task-abc123
```

## 更新

```bash
npx skills update ai-video-skill
```

或手动更新：

```bash
cd ~/.claude/skills/ai-video && git pull
```

## 架构

```
你的 Agent ──→ Skill（courier，搬运数据）──→ API 服务端（AI 编剧 + 渲染）
                                                    │
                                                    └── 返回 4K 视频
```

- Skill 只做数据搬运，不包含任何 AI 逻辑
- 所有创意决策（分镜编排、场景类型选择）由服务端 AI 完成
- 支持上传自定义素材（图片/视频/音频，≤50MB）

## 支持的视频类型

- 产品介绍 / 功能演示
- 品牌宣传片
- 技术方案介绍
- 企业/团队介绍
- 中文 / 英文

## License

MIT
