from TTS.api import TTS

# 下载模型: TTS --list_models 找可用模型
TTS_MODEL = "tts_models/en/vctk/vits"

tts = TTS(TTS_MODEL)

def synthesize_speech(text, output_path="data/output.wav"):
    # emotion 参数视模型支持情况而定
    tts.tts_to_file(text=text, file_path=output_path)
    return output_path
