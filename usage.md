# LightSpeechRecognitionModel - 技术使用手册

> **作用**: 记录项目技术细节、使用规范、自定义修改点，便于快速恢复上下文和定位问题
> **更新时机**: 每次完成技术实现后更新
> **对应文档**: [project.md](project.md)（整体方向与进度）

---

## 一、项目架构速览

```
LightSpeechRecognitionModel/
├── src/
│   └── moonshine_diarization/       # 【核心】我们的应用层代码
│       ├── __init__.py              # 导出 ASREngine
│       └── asr_engine.py            # 【重点】Moonshine ASR 封装层
├── tests/
│   └── test_asr.py                  # ASR 引擎测试脚本
├── requirements.txt                 # 依赖列表
├── usage.md                         # 本文档（技术细节）
└── project.md                       # 项目大纲（整体方向）
```

**关键原则**: 
- `moonshine-voice` 是官方包（只读，不修改）
- `src/moonshine_diarization/` 是我们的代码（可自由修改）
- Phase 2 需要修改模型源码时，通过 Git Submodule 引入 Fork 的 moonshine

---

## 二、核心组件使用指南

### 2.1 ASR 引擎 (`ASREngine`)

**文件位置**: `src/moonshine_diarization/asr_engine.py`

**设计目的**: 隔离 `moonshine-voice` 底层 API，提供简洁稳定的接口

**使用方法**:

```python
from moonshine_diarization import ASREngine

# 初始化（自动下载/加载模型）
engine = ASREngine("tiny-en")

# 查看模型信息
info = engine.get_model_info()
# 返回: {"model_name": "tiny-en", "model_arch": "0", "model_path": "..."}

# 转写 WAV 文件
result = engine.transcribe("path/to/audio.wav")
print(result)  # "Hello world"

# 转写音频数据（numpy 数组）
import numpy as np
audio_data = np.zeros(16000, dtype=np.float32).tolist()
result = engine.transcribe_audio_data(audio_data, 16000)
```

**支持的模型**:

| 模型名称 | 参数 | 用途 |
|---------|------|------|
| `tiny-en` | ~15M | 速度优先，实时应用 |
| `base-en` | ~26M | 平衡速度和精度 |
| `tiny-streaming-en` | - | 流式识别 |
| `base-streaming-en` | - | 流式识别 |

**音频格式要求**:
- 格式: WAV
- 采样率: 16kHz（推荐）
- 通道: 单声道

---

## 三、自定义修改点（重点）

### 3.1 当前修改

| 文件 | 修改内容 | 原因 |
|------|---------|------|
| `src/moonshine_diarization/asr_engine.py` | 新建 | 封装 moonshine-voice API，隔离底层变化 |
| `src/moonshine_diarization/__init__.py` | 导出 ASREngine | 简化导入路径 |
| `tests/test_asr.py` | 新建 | ASR 引擎功能测试 |
| `requirements.txt` | 替换 `moonshine` 为 `moonshine-voice>=0.0.61` | 使用官方 PyPI 包 |

### 3.2 待修改（Phase 2）

| 计划 | 文件/位置 | 说明 |
|------|----------|------|
| Git Submodule | `moonshine/` 目录 | 引入 Fork 的 moonshine 源码 |
| 模型结构修改 | `moonshine/python/src/...` | 修改 encoder/decoder |
| 参数调整 | `moonshine/python/src/...` | 调整模型参数 |

---

## 四、常见问题排查

### 4.1 模型加载失败

**现象**: `ASREngine` 初始化报错

**排查步骤**:
1. 检查 `moonshine-voice` 是否安装: `pip show moonshine-voice`
2. 检查模型文件是否存在: 查看 `get_model_path("tiny-en")` 返回路径
3. 网络问题: 首次加载需从 CDN 下载模型文件

### 4.2 音频转写失败

**现象**: `transcribe()` 报错或返回空字符串

**排查步骤**:
1. 检查音频格式是否为 WAV
2. 检查采样率是否为 16kHz
3. 检查音频是否有效（非静音、非损坏）
4. 查看 `moonshine_voice.load_wav_file()` 是否能正常加载

### 4.3 Git Submodule 问题

**现象**: `moonshine/` 目录为空或克隆失败

**原因**: GitHub 网络不稳定 / LFS 配额限制

**解决**: 
- 暂时跳过 submodule，使用 `pip install moonshine-voice`
- 等网络稳定后重新配置: `git submodule update --init`

---

## 五、开发规范

### 5.1 代码风格
- 遵循 PEP 8
- 类型注解: 函数参数和返回值加类型提示
- 文档字符串: 所有公共方法添加 docstring

### 5.2 测试要求
- 新增功能必须配套测试
- 运行测试: `python tests/test_asr.py`

### 5.3 提交规范
- 提交前更新 `usage.md` 和 `project.md`
- commit message 格式: `type: description`
  - `feat`: 新功能
  - `fix`: 修复
  - `docs`: 文档
  - `test`: 测试
  - `refactor`: 重构

---

## 六、独立运行指南（不依赖 ASREngine）

### 6.1 环境准备

**依赖安装**:
```bash
pip install moonshine-voice numpy scipy
```

**验证安装**:
```python
import moonshine_voice
print(moonshine_voice.__version__)
```

### 6.2 模型文件结构

Moonshine 模型文件位于 `moonshine_voice/assets/` 目录下：

```
moonshine_voice/assets/
├── tiny-en/                          # tiny-en 模型目录
│   ├── encoder_model.ort             # Encoder ONNX 模型 (~13 MB)
│   ├── decoder_model_merged.ort      # Decoder ONNX 模型 (~29 MB)
│   └── tokenizer.bin                 # Tokenizer 词表 (~0.2 MB)
├── base-en/                          # base-en 模型目录（如有）
│   └── ...
└── beckett.wav                       # 内置示例音频
```

**模型文件说明**:
| 文件 | 大小 | 作用 |
|------|------|------|
| `encoder_model.ort` | ~13 MB | 音频特征编码器（ONNX格式） |
| `decoder_model_merged.ort` | ~29 MB | 文本解码器（ONNX格式） |
| `tokenizer.bin` | ~0.2 MB | 文本分词器词表 |

### 6.3 独立运行完整流程

```python
import time
from moonshine_voice import get_model_path, ModelArch, load_wav_file
from moonshine_voice.transcriber import Transcriber

# 步骤 1: 获取模型路径
model_path = get_model_path("tiny-en")
print(f"模型路径: {model_path}")

# 步骤 2: 选择模型架构
model_arch = ModelArch.TINY  # 可选: TINY, BASE, TINY_STREAMING, BASE_STREAMING

# 步骤 3: 创建 Transcriber（加载模型）
transcriber = Transcriber(model_path, model_arch)
print(f"Transcriber 版本: {transcriber.get_version()}")

# 步骤 4: 加载音频
audio_data, sample_rate = load_wav_file("audio.wav")
print(f"音频: {len(audio_data)} 样本, {sample_rate} Hz")

# 步骤 5: 执行转写
transcript = transcriber.transcribe_without_streaming(audio_data, sample_rate)

# 步骤 6: 解析结果
for line in transcript.lines:
    print(f"[{line.start_time:.2f}s] {line.text}")

# 步骤 7: 释放资源
transcriber.close()
```

### 6.4 关键参数说明

**ModelArch 枚举**:
| 值 | 名称 | 说明 |
|----|------|------|
| 0 | `TINY` | tiny-en, ~15M 参数 |
| 1 | `BASE` | base-en, ~26M 参数 |
| 2 | `TINY_STREAMING` | tiny-streaming-en, 流式识别 |
| 3 | `BASE_STREAMING` | base-streaming-en, 流式识别 |
| 4 | `SMALL_STREAMING` | small-streaming-en |
| 5 | `MEDIUM_STREAMING` | medium-streaming-en |

**Transcriber 初始化参数**:
```python
Transcriber(
    model_path: str | Path,      # 模型目录路径
    model_arch: ModelArch,        # 模型架构
    update_interval: float = 0.5, # 流式更新间隔（秒）
    options: dict = None,         # 高级 C API 选项
    spelling_model_path: str = None,  # 拼写模型路径（可选）
)
```

**transcribe_without_streaming 参数**:
```python
transcriber.transcribe_without_streaming(
    audio_data: List[float],   # 音频采样数据（PCM float, -1.0 ~ 1.0）
    sample_rate: int = 16000,  # 采样率（推荐 16000）
    flags: int = 0,            # 标志位（0 为默认）
)
```

### 6.5 返回结果结构

```python
# Transcript 对象
transcript.lines  # List[TranscriptLine]

# TranscriptLine 对象属性
line.text                           # 识别文本
line.start_time                     # 开始时间（秒）
line.duration                       # 持续时间（秒）
line.is_complete                    # 是否完成
line.speaker_id                     # 说话人ID
line.speaker_index                  # 说话人索引
line.last_transcription_latency_ms  # 转写延迟（毫秒）
line.words                          # 词级别时间戳 List[WordTiming]

# WordTiming 对象
word.word       # 单词文本
word.start      # 开始时间
word.end        # 结束时间
word.confidence # 置信度
```

## 七、关键 API 参考

### 7.1 ASREngine（封装层）

```python
class ASREngine:
    def __init__(self, model_name: str = "tiny-en") -> None
    def transcribe(self, audio_path: Union[str, Path]) -> str
    def transcribe_audio_data(self, audio_data: List[float], sample_rate: int = 16000) -> str
    def get_model_info(self) -> dict
    @staticmethod
    def list_models() -> List[str]
```

### 7.2 底层 API（独立运行）

```python
from moonshine_voice import get_model_path, ModelArch, load_wav_file
from moonshine_voice.transcriber import Transcriber

model_path = get_model_path("tiny-en")           # 获取模型路径
transcriber = Transcriber(model_path, ModelArch.TINY)  # 创建转写器
audio_data, sample_rate = load_wav_file("test.wav")    # 加载音频
transcript = transcriber.transcribe_without_streaming(audio_data, sample_rate)
```

---

## 七、外部依赖

| 包名 | 版本 | 用途 |
|------|------|------|
| moonshine-voice | >=0.0.61 | ASR 核心 |
| numpy | - | 音频数据处理 |
| scipy | - | 音频处理 |
| torch | 2.3.0 | 深度学习框架（后续使用）|
| pyannote.audio | - | 说话人分离（后续使用）|

---

## 八、更新日志

### 2026-05-31
- 使用 test_data_Eng 数据集完成实际音频转写测试
- 修复 `ASREngine.transcribe()` Bug：`Transcript` 对象无 `text` 属性，改为从 `lines` 列表拼接
- 添加音频格式转换工具（8kHz -> 16kHz，int16 PCM）
- 测量推理速度：tiny-en RTF ~0.14-0.19，满足实时要求
- 理解 moonshine voice 架构：Python C API 封装 + ONNX Runtime 推理
- 更新 project.md 和 usage.md 文档

### 2026-05-30
- 创建 `ASREngine` 封装层
- 安装 `moonshine-voice` v0.0.61
- 完成基础测试（模型加载、静音转写）
- 尝试配置 Git Submodule（因网络问题暂停）

---

> **提示**: 本文档与 `project.md` 配合使用。`project.md` 关注"做什么"，本文档关注"怎么做"。
