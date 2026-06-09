import sys
from pathlib import Path

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from moonshine_diarization import ASREngine


def test_list_models():
    """测试列出模型"""
    models = ASREngine.list_models()
    print(f"可用模型: {models}")
    assert len(models) > 0
    assert "tiny-en" in models
    print("[OK] 列出模型测试通过")


def test_init_engine():
    """测试初始化引擎"""
    engine = ASREngine("tiny-en")
    info = engine.get_model_info()
    print(f"\n引擎信息:")
    print(f"  名称: {info['model_name']}")
    print(f"  架构: {info['model_arch']}")
    print(f"  路径: {info['model_path']}")
    assert engine.model_name == "tiny-en"
    print("[OK] 初始化引擎测试通过")


def test_transcribe_silence():
    """测试转写静音音频"""
    engine = ASREngine("tiny-en")

    # 创建 1 秒静音音频数据
    import numpy as np
    sample_rate = 16000
    duration = 1
    samples = np.zeros(int(sample_rate * duration), dtype=np.float32)
    audio_data = samples.tolist()

    result = engine.transcribe_audio_data(audio_data, sample_rate)
    print(f"\n静音音频转写结果: '{result}'")
    print("[OK] 转写静音音频测试通过")


if __name__ == "__main__":
    print("=" * 50)
    print("ASR 引擎测试")
    print("=" * 50)

    try:
        test_list_models()
        test_init_engine()
        test_transcribe_silence()

        print("\n" + "=" * 50)
        print("所有测试通过!")
        print("=" * 50)
    except Exception as e:
        print(f"\n[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
