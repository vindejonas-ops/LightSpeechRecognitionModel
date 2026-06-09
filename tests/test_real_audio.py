import sys
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from moonshine_diarization import ASREngine
from scipy.io import wavfile
import numpy as np


def convert_to_16khz(input_path: str, output_path: str):
    """将音频转换为 16kHz 单声道 float32"""
    sr, data = wavfile.read(input_path)
    
    # 转换为单声道（如果是立体声）
    if data.ndim > 1:
        data = data.mean(axis=1)
    
    # 转换为 float32，范围 [-1, 1]
    if data.dtype == np.int16:
        data = data.astype(np.float32) / 32768.0
    elif data.dtype == np.int32:
        data = data.astype(np.float32) / 2147483648.0
    else:
        data = data.astype(np.float32)
    
    # 重采样到 16kHz（简单线性插值）
    if sr != 16000:
        # 计算新的样本数
        duration = len(data) / sr
        new_length = int(duration * 16000)
        # 线性插值
        old_indices = np.linspace(0, len(data) - 1, len(data))
        new_indices = np.linspace(0, len(data) - 1, new_length)
        data = np.interp(new_indices, old_indices, data).astype(np.float32)
    
    # 转换为 int16 PCM 格式（moonshine_voice 只支持 format=1 PCM）
    data_int16 = (data * 32767).clip(-32768, 32767).astype(np.int16)
    wavfile.write(output_path, 16000, data_int16)
    return output_path, 16000, len(data) / 16000


def test_transcribe():
    """测试实际音频转写"""
    print("=" * 60)
    print("Moonshine Tiny 实际音频转写测试")
    print("=" * 60)
    
    # 初始化引擎
    print("\n[1/4] 初始化 ASREngine (tiny-en)...")
    start = time.time()
    engine = ASREngine("tiny-en")
    init_time = time.time() - start
    print(f"      初始化耗时: {init_time:.2f} 秒")
    print(f"      模型信息: {engine.get_model_info()}")
    
    # 准备音频
    input_audio = "C:/Users/20922/Desktop/计算机/Machine Learning/test_data/test_data_Eng/OSR_us_000_0010_8k.wav"
    output_audio = "C:/Users/20922/Desktop/计算机/Machine Learning/test_data/test_data_Eng/OSR_us_000_0010_16k.wav"
    
    print(f"\n[2/4] 转换音频格式 (8kHz -> 16kHz)...")
    converted_path, sr, duration = convert_to_16khz(input_audio, output_audio)
    print(f"      原始文件: {input_audio}")
    print(f"      转换后文件: {converted_path}")
    print(f"      采样率: {sr} Hz")
    print(f"      时长: {duration:.2f} 秒")
    
    # 运行转写
    print(f"\n[3/4] 运行转写...")
    start = time.time()
    result = engine.transcribe(converted_path)
    elapsed = time.time() - start
    rtf = elapsed / duration
    
    print(f"      识别结果: '{result}'")
    print(f"      转写耗时: {elapsed:.2f} 秒")
    print(f"      音频时长: {duration:.2f} 秒")
    print(f"      RTF (实时因子): {rtf:.4f}")
    print(f"      是否实时 (RTF < 1): {'是' if rtf < 1 else '否'}")
    
    # 测试第二个音频
    print(f"\n[4/4] 测试第二个音频...")
    input_audio2 = "C:/Users/20922/Desktop/计算机/Machine Learning/test_data/test_data_Eng/OSR_us_000_0011_8k.wav"
    output_audio2 = "C:/Users/20922/Desktop/计算机/Machine Learning/test_data/test_data_Eng/OSR_us_000_0011_16k.wav"
    converted_path2, sr2, duration2 = convert_to_16khz(input_audio2, output_audio2)
    
    start = time.time()
    result2 = engine.transcribe(converted_path2)
    elapsed2 = time.time() - start
    rtf2 = elapsed2 / duration2
    
    print(f"      识别结果: '{result2}'")
    print(f"      转写耗时: {elapsed2:.2f} 秒")
    print(f"      音频时长: {duration2:.2f} 秒")
    print(f"      RTF: {rtf2:.4f}")
    
    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60)
    
    return {
        "audio1": {"result": result, "duration": duration, "elapsed": elapsed, "rtf": rtf},
        "audio2": {"result": result2, "duration": duration2, "elapsed": elapsed2, "rtf": rtf2},
    }


if __name__ == "__main__":
    results = test_transcribe()
