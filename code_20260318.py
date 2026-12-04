import numpy as np
import sounddevice as sd
import whisper

# 加载一次模型就行，不要放函数里反复加载
model = whisper.load_model("base")

def listen_and_recognize_memory(duration=2.0, fs=16000):
    """
    录音并直接在内存识别，不写盘
    :param duration: 录音时长（秒）
    :param fs: 采样率，Whisper 推荐 16000
    :return: A/B/C/D 或 None
    """
    print(f"正在听 {duration} 秒...")

    # 👉 直接在内存录音，得到 numpy 数组
    audio_data = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="float32"
    )
    sd.wait()  # 等待录音结束

    # 👉 直接把内存数据喂给 Whisper，不写盘！
    audio = audio_data.flatten()
    result = model.transcribe(audio, language="zh", fp16=False)

    text = result["text"].strip().upper()
    print("识别结果:", text)

    # 只提取第一个出现的 ABCD
    for c in text:
        if c in "ABCD":
            return c
    return None
