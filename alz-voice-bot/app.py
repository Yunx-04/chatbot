import gradio as gr
from workflow import workflow
from db import init_db

init_db()


def chat(patient_id, audio):
    # 1. 语音转文字
    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(audio)
        tmp_path = tmp.name

    from asr import transcribe_audio
    text = transcribe_audio(tmp_path)

    # 2. 执行 LangGraph 工作流
    state = {"patient_id": patient_id, "last_input": text}
    result = workflow.invoke(state)

    # 3. 返回文字和语音
    return result["response"], "data/output.wav"


iface = gr.Interface(
    fn=chat,
    inputs=[gr.Textbox(label="Patient ID"), gr.Audio(sources=["microphone"], type="filepath")],
    outputs=[gr.Textbox(label="AI Response"), gr.Audio(type="filepath", label="AI Voice")]
)

if __name__ == "__main__":
    iface.launch()
