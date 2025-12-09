## API 说明文档（v1）

- 根路径：`/api/v1`
- 统一返回：

```json
{
  "code": 0,
  "message": "OK",
  "data": { ... }
}
```

失败时 `code != 0`，`message` 为错误描述，`data` 可为空对象。

---

### 1. 项目 Project

#### 1.1 获取项目详情
`GET /projects/{project_id}`

**Query**
- `withScenes` (bool, default true)：是否包含场景列表。

**Response**
```json
{
  "code": 0,
  "message": "OK",
  "data": {
    "id": "proj-1",
    "name": "我的新视频",
    "settings": {
      "resolution": "1080p",
      "aspectRatio": "16:9",
      "voiceId": "zh-CN-XiaoxiaoNeural",
      "bgmUrl": null,
      "bgmVolume": 0.4
    },
    "scenes": [ { ...Scene } ],
    "createdAt": 1733300000,
    "updatedAt": 1733300000
  }
}
```

#### 1.2 更新项目设置
`PUT /projects/{project_id}/settings`

```json
{
  "resolution": "4k",
  "aspectRatio": "16:9",
  "voiceId": "en-US-GuyNeural",
  "bgmUrl": "https://.../bgm.mp3",
  "bgmVolume": 0.2
}
```

返回更新后的项目数据。

---

### 2. 场景 Scene

#### 2.1 创建场景
`POST /projects/{project_id}/scenes`

```json
{
  "text": "",
  "transition": "fade"
}
```

返回：
```json
{
  "code": 0,
  "message": "OK",
  "data": { "sceneId": "scene-uuid" }
}
```

#### 2.2 更新场景
`PUT /scenes/{scene_id}`

请求字段（全部可选）：
```json
{
  "imageUrl": "https://...",
  "text": "脚本内容",
  "transition": "slide",
  "duration": 4.5,
  "subtitles": [
    {"start": 0.0, "end": 1.2, "text": "第一句"},
    {"start": 1.2, "end": 2.8, "text": "第二句"}
  ]
}
```

如果 `duration` 未传，后台会依据音频时长自动更新。

#### 2.3 删除场景
`DELETE /scenes/{scene_id}`

返回 `{ "code": 0, "message": "deleted", "data": {} }`

#### 2.4 场景排序
`POST /projects/{project_id}/scenes/reorder`

```json
{
  "sceneIds": ["scene-2", "scene-1", "scene-3"]
}
```

---

### 3. 媒体 Media

#### 3.1 文本生成图片
`POST /media/generate-image`

```json
{
  "sceneId": "scene-1",
  "prompt": "海边日出，柔光"
}
```

返回：
```json
{
  "code": 0,
  "message": "OK",
  "data": {
    "imageUrl": "https://.../media/proj1/scene1/image.jpg"
  }
}
```

#### 3.2 图片生成脚本
`POST /media/generate-script`

```json
{
  "sceneId": "scene-1",
  "imageUrl": "https://.../image.jpg"
}
```

返回脚本文本，后端同步写入场景。

#### 3.3 文本生成音频 + 字幕
`POST /media/generate-audio`

```json
{
  "sceneId": "scene-1",
  "text": "欢迎来到海边...",
  "voiceId": "zh-CN-XiaoxiaoNeural"
}
```

响应：
```json
{
  "code": 0,
  "message": "OK",
  "data": {
    "audioUrl": "https://.../scene1/audio.mp3",
    "duration": 5.24,
    "subtitles": [
      {"start": 0.0, "end": 1.8, "text": "欢迎来到"},
      {"start": 1.8, "end": 5.24, "text": "明媚的海边世界"}
    ]
  }
}
```

- `duration` 来源于实际 MP3 长度。
- `subtitles` 由 WhisperX 生成，后端会同步写入场景。

#### 3.4 上传图片/音频（可选）
`POST /media/upload`
- 支持 multipart/form-data，返回文件 URL。

---

### 4. 导出 Export

#### 4.1 触发导出
`POST /projects/{project_id}/export`

```json
{
  "format": "mp4",
  "resolution": "1080p",
  "includeBgm": true
}
```

返回：
```json
{
  "code": 0,
  "message": "queued",
  "data": {
    "taskId": "export-uuid"
  }
}
```

后台启动 MoviePy 流程生成视频，可使用 BackgroundTasks 或 Celery。

#### 4.2 查询导出任务
`GET /export/{task_id}`

```json
{
  "code": 0,
  "message": "OK",
  "data": {
    "taskId": "export-uuid",
    "status": "processing",        // queued / processing / finished / failed
    "progress": 42,
    "videoUrl": null,
    "error": null
  }
}
```

任务完成后 `videoUrl` 返回下载链接。

---

### 5. 健康检查
`GET /health`

```json
{
  "code": 0,
  "message": "OK",
  "data": {
    "status": "healthy",
    "timestamp": 1733300000
  }
}
```

---

### 6. 模型定义参考

```jsonc
Scene {
  id: string,
  imageUrl: string,
  imagePrompt?: string,
  text: string,
  audioUrl?: string,
  subtitles: SubtitleSegment[],
  duration: number,        // 秒
  transition: "fade" | "slide" | "none",
  createdAt: number,
  updatedAt: number
}

SubtitleSegment {
  start: number,           // 秒
  end: number,
  text: string
}
```

---

### 7. 错误码约定（可扩展）

| code | 描述 |
| --- | --- |
| 0 | 成功 |
| 1001 | 参数校验失败 |
| 2001 | 项目不存在 |
| 2002 | 场景不存在 |
| 3001 | AI 服务失败（TTS/Whisper） |
| 3002 | 导出失败 |
| 5000 | 未知异常 |

所有错误统一结构：
```json
{
  "code": 3001,
  "message": "无法生成音频：edge-tts 超时",
  "data": {}
}
```

---

通过以上接口定义，前端可以：
- 在时间轴上 CRUD 场景；
- 触发 AI 生图、生文案、生成音频/字幕；
- 根据真实音频时长驱动场景时长；
- 最终一键导出视频并查询状态。

如需新增接口或字段，请在开发前补充至本文档。 

