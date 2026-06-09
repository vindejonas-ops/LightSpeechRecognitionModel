# LightSpeechRecognitionModel - 项目大纲

> **最近更新**: 2026-05-30
> **当前阶段**: Phase 1 - Moonshine Tiny 运行与理解

---

## 一、项目概述

### 1.1 项目背景

本项目是**期末机器学习课程**的延伸课程项目，全程使用 AI 工具（DO EVERYTHING WITH AI）进行自动化工作流程和代码开发。

### 1.2 课程要求

| 要求 | 实现方案 |
|------|---------|
| 多说话人重叠语音区分 | PyAnnote.audio 说话人分离 |
| LLM + ASR 协同 | GPT-2/T5-small 后处理纠错 |
| LLM 与 ASR 结合 | 语音识别 + LLM 后处理 |
| 边缘设备应用 | ONNX 量化 + 树莓派5部署 |

### 1.3 技术选型

| 组件 | 选型 | 说明 |
|------|------|------|
| ASR 核心 | Moonshine Tiny → v2 Small | ~15-26M 参数，轻量级 |
| 说话人分离 | PyAnnote.audio | 开源说话人 diarization |
| LLM (后续) | GPT-2 / T5-small / Phi-2 | 轻量级 LLM |
| 语音合成 (后续) | Kokoro | 小型语音合成模型 |
| 边缘部署 | ONNX Runtime | 树莓派5 (ARM64) |

### 1.4 长期目标

- 即时翻译
- 会议纪要流式转写
- 上位机中转等实际场景

### 1.5 仓库信息

- **GitHub**: https://github.com/vindejonas-ops/LightSpeechRecognitionModel
- **HuggingFace**: https://huggingface.co/Ch1kage/LightSpeechRecognitionModel
- **模型路线**: Tiny (理解) → v2 Small (120M, 量化后~0.5s延迟) → ONNX → 树莓派

---

## 二、实施阶段（顶层结构）

```
Phase 0: 项目初始化 (已完成)
└── 完成项目结构、Docker、CI/CD、GitHub 推送

Phase 1: Moonshine Tiny 运行与理解 (当前)
├── Colab 环境搭建
├── 模型加载与 demo 测试
├── 源码下载与架构分析
└── 测试结果记录

Phase 2: Moonshine Tiny 调整与修改
├── 模型结构理解
├── 参数分析
└── 针对性改进尝试

Phase 3: 多说话人分离性能确认
├── PyAnnote.audio 集成
├── 2-3 人重叠语音测试
└── 分离效果评估

Phase 4: 边缘设备部署 (v2 Small)
├── v2 Small 模型迁移
├── ONNX 导出与量化
└── 树莓派5部署测试

Phase 5: LLM + ASR 协同
├── GPT-2/T5-small 集成
├── ASR 后处理纠错
└── 端到端测试

Phase 6: 扩展功能 (后续)
├── RAG 知识库集成
├── Kokoro 语音合成
└── 即时翻译 / 会议纪要
```

---

## 三、当前阶段详情 (Phase 1)

### 3.1 阶段目标

**目标**: 在 Colab 上运行 Moonshine Tiny，理解模型架构，记录测试结果

### 3.2 任务清单

| 任务 | 状态 | 说明 |
|------|------|------|
| Colab 环境搭建 | ✅ 已提供脚本 | 安装 moonshine, torch, pyannote.audio |
| Moonshine Tiny 模型加载 | 🔄 进行中 | 运行测试代码 |
| demo 音频识别测试 | ⏳ 待做 | 用 Moonshine 自带音频 |
| 自定义音频识别测试 | ⏳ 待做 | 上传测试音频 |
| 源码下载与架构分析 | ⏳ 待做 | 下载 GitHub 源码，理解代码块 |
| 测试结果记录 | ⏳ 待做 | WER、推理速度、效果截图 |
| Push 测试 commit 到 GitHub | ⏳ 待做 | 记录测试结果到仓库 |

### 3.3 Colab 测试代码

```python
# 安装依赖
!pip install -q moonshine torch torchaudio pyannote.audio transformers
!apt-get install -q -y ffmpeg libsndfile1

# 检查环境
import torch
print(f"PyTorch: {torch.__version__}")
print(f"CUDA: {torch.cuda.is_available()}")

# 加载模型
import moonshine
model = moonshine.load_model("moonshine/tiny")

# 测试识别
audio, sr = moonshine.load_audio(moonshine.example_audio_path())
result = model.transcribe(audio, sr)
print(f"识别结果: {result}")
```

### 3.4 预期交付物

- [ ] Colab 测试截图/输出
- [ ] 推理速度记录 (RTF 或 ms/audio)
- [ ] 识别效果评估
- [ ] 模型架构分析笔记
- [ ] GitHub 测试 commit

---

## 四、阶段进度状态

### 4.1 总体进度

```
[====================------------------] 16% (Phase 1 进行中)
```

### 4.2 最近完成 (2026-05-30)

| 功能 | 状态 | 备注 |
|------|------|------|
| 项目初始化 | ✅ 完成 | Dockerfile, docker-compose, CI/CD |
| GitHub 推送 | ✅ 完成 | SSH 认证，master 分支 |
| Colab 测试脚本 | ✅ 完成 | 已提供完整测试代码 |

### 4.3 待进行

| 功能 | 优先级 | 备注 |
|------|--------|------|
| Colab 运行测试 | P0 | 运行上述测试代码 |
| 测试结果记录 | P0 | 记录到 GitHub |
| 源码架构分析 | P1 | 下载理解 moonshine 源码 |

---

## 五、会议纪要模板（每次对话结束时填写）

### 5.1 对话摘要

```
日期: _______
对话轮次: _______
完成内容:
-

下一步:
-

待解决问题:
-
```

### 5.2 决策记录

```
日期: 2026-05-30
- 决定使用 Moonshine v2 Small (120M) 作为最终模型
- 边缘部署优先级：尽量做
- LLM 集成：后续拓展，暂不作为课程必须
```

---

## 六、关键链接

| 资源 | 链接 |
|------|------|
| GitHub 仓库 | https://github.com/vindejonas-ops/LightSpeechRecognitionModel |
| HuggingFace | https://huggingface.co/Ch1kage/LightSpeechRecognitionModel |
| Moonshine GitHub | https://github.com/vindejonas-ops/moonshine |
| PyAnnote | https://github.com/pyannote/pyannote-audio |

---

## 七、备注

> **重要**: 每次大对话结束时，必须更新此文档的「阶段进度状态」和「会议纪要模板」部分，确保 AI 在超出上下文后能快速恢复项目理解。
