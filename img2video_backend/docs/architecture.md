## img2video_backend 架构设计

### 1. 目标与定位

`img2video_backend` 为 `img2video_final` 项目的后端服务，负责：

- 暴露统一的 RESTful API，供前端 `img2video_frontend` 操作项目、场景、媒体资源。
- 集成 AI 能力：图生图（占位）、文本转语音（Edge-TTS）、语音转字幕（WhisperX）。
- 调度本地多媒体工具（MoviePy/FFmpeg），将场景拼装成带字幕、音频同步的视频文件。
- 维护项目数据（暂存于内存 + JSON 文件），并确保接口返回统一格式。

### 2. 模块划分

```
img2video_backend/
└─ app/
   ├─ main.py                 # FastAPI 入口、CORS、中间件
   ├─ api/
   │  └─ v1/
   │     ├─ scenes.py         # 场景 CRUD、排序
   │     ├─ media.py          # 图片/脚本/音频生成
   │     ├─ projects.py       # 项目设置、导出、查询
   │     ├─ export.py         # 导出任务状态
   ├─ schemas/                # Pydantic 模型、统一响应
   ├─ services/
   │  ├─ scenes.py            # 业务逻辑（写 JSON、更新状态）
+   │  ├─ audio.py             # Edge-TTS + WhisperX 封装
   │  ├─ media.py             # 图像生成、上传占位实现
   │  ├─ export.py            # MoviePy 合成视频、写文件
   ├─ core/
   │  ├─ config.py            # 环境变量、路径、AI Key
   │  ├─ ai_clients.py        # 可切换的 AI 服务（Mock / 真实现）
   │  ├─ responses.py         # 统一返回格式、中间件
   ├─ storage/
   │  ├─ repo.py              # In-memory + JSON Repository
   │  ├─ file_store.py        # 媒体文件保存/URL 生成
   ├─ utils/
   │  ├─ audio_utils.py       # 计算音频时长、格式转换
   │  └─ video_utils.py       # Subtitle → SRT、校验
   └─ data/projects.json      # 运行时数据文件（git 忽略）
docs/
├─ architecture.md            # 本文件
└─ api.md                     # 接口说明
```

### 3. 数据与存储

- **暂不接数据库**：通过 `Repository` 抽象维护项目数据，默认实现使用内存字典并定期写入 `data/projects.json`。
- **媒体文件**：存储在 `storage/media/<project_id>/<scene_id>/`，包括图片副本、MP3、字幕 JSON、临时视频片段等。`file_store` 负责生成本地 URL（如 `/static/...`）。
- **导出文件**：最终视频保存为 `/exports/{project_id}/{timestamp}.mp4`。

### 4. 统一响应格式

所有 API 均返回：

```json
{
  "code": 0,
  "message": "OK",
  "data": { ... }   // 业务内容，可为空对象
}
```

- `code = 0` 表示成功；非 0 为业务/系统错误。
- 通过中间件捕获 FastAPI/自定义异常，统一转换为上述结构。
- `StandardResponse[T]` 泛型模型封装 `data`，路由函数内部只需返回业务数据。

### 5. 核心流程

#### 5.1 场景编辑
1. `POST /projects/{id}/scenes`：创建新场景（仅含空白字段）。
2. `PUT /scenes/{scene_id}`：更新图片 URL、脚本、转场等。
3. `POST /media/generate-image`：调用 AI 或 Mock 生成图片并回写场景。

#### 5.2 音频 + 字幕生成
1. 前端触发 `POST /media/generate-audio`，提交 `scene_id + text + voice_id`。
2. 服务端使用 `edge-tts` 生成 MP3 → 保存至 `media/*`。
3. 通过 `pydub`/`mutagen` 读取 **精准时长**（秒），并写入 `scene.duration`。
4. 调用 `whisperx`：
   - Whisper 模型转写获取初始文本、语种。
   - 使用对齐模型生成 `[(start, end, text), ...]`。
   - 保存字幕 JSON 及 `.srt`，附加到场景数据 `scene.subtitles`。

#### 5.3 图文合成视频（MoviePy）
1. `POST /projects/{id}/export`：
   - 依序遍历场景，结合图片 + 音频 + 字幕生成单独 `VideoClip`。
   - 表层逻辑：
     ```python
     clip = ImageClip(image).set_duration(duration).resize(resolution)
     txt_clips = [make_subtitle_clip(seg) for seg in subtitles]
     scene_clip = CompositeVideoClip([clip, *txt_clips]).set_audio(AudioFileClip(mp3))
     ```
   - 转场支持 `crossfadein/out`、`slide_in/out` 等 MoviePy FX，实现 `scene.transition` 定义。
2. 使用 `concatenate_videoclips(..., method="compose")` 将所有场景拼接。
3. 如果配置了背景音乐（BGM），通过 `CompositeAudioClip` 混音。
4. 输出 `mp4`，返回 `task_id` + 下载 URL。

### 6. 任务/扩展点

- **异步导出**：初期可使用 FastAPI `BackgroundTasks`；如需扩展可接 Celery + Redis。
- **AI 服务替换**：`core/ai_clients.py` 抽象 `generate_image/script/speech`，使用策略模式切换 Mock/真实。
- **权限/多用户**：预留 `project.owner_id` 字段，未来接入 Auth 时可快速扩展。
- **监控 & 日志**：封装 logger，将关键操作（TTS、导出）记录到 `logs/`。

### 7. 依赖建议

| 功能 | 库 |
| --- | --- |
| Web 框架 | `fastapi`, `uvicorn[standard]` |
| 数据模型 | `pydantic` |
| CORS/配置 | `python-dotenv`, `pydantic-settings` |
| AI 集成 | `edge-tts`, `whisperx`, `torch` (whisperx需求) |
| 音频处理 | `pydub`, `mutagen`, `soundfile` |
| 视频处理 | `moviepy`, `ffmpeg` (系统依赖) |
| 通用 | `httpx`, `python-multipart`（上传） |

所有大体积模型依赖（如 `torch`, `whisperx`）应在文档中注明环境要求，必要时提供 Mock 模式以便快速运行。

### 8. 运行模式

1. 创建虚拟环境，安装 `requirements.txt`。
2. 准备 `.env`：
   ```
   APP_ENV=dev
   STORAGE_ROOT=./storage
   EXPORT_ROOT=./exports
   EDGE_TTS_VOICE=zh-CN-XiaoxiaoNeural
   ```
3. `uvicorn app.main:app --reload`
4. 前端通过 `.env` 配置 `VITE_API_BASE_URL` 指向 `http://localhost:8000`.

---

此设计在不接数据库的情况下提供清晰的扩展路径，同时满足“统一返回格式、真实音频时长、MoviePy 导出”的核心需求。若需调整某个模块或流程，欢迎继续反馈。 

