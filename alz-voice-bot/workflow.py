from langgraph.graph import StateGraph, END
from db import save_conversation, get_history
from tts import synthesize_speech
import openai

openai.api_key = "YOUR_OPENAI_API_KEY"

# 定义对话状态
class PatientState(dict):
    patient_id: str
    last_input: str
    response: str

def asr_node(state: PatientState):
    # 这里假设 state["last_input"] 已是文字
    return state

def llm_node(state: PatientState):
    history = get_history(state["patient_id"])
    messages = [{"role": "system", "content": "You are a supportive companion for Alzheimer patients."}]
    messages += history
    messages.append({"role": "user", "content": state["last_input"]})

    resp = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    answer = resp.choices[0].message.content
    state["response"] = answer
    save_conversation(state["patient_id"], "user", state["last_input"])
    save_conversation(state["patient_id"], "assistant", answer)
    return state

def tts_node(state: PatientState):
    synthesize_speech(state["response"])
    return state

# 定义 LangGraph
graph = StateGraph(PatientState)
graph.add_node("asr", asr_node)
graph.add_node("llm", llm_node)
graph.add_node("tts", tts_node)

graph.set_entry_point("asr")
graph.add_edge("asr", "llm")
graph.add_edge("llm", "tts")
graph.add_edge("tts", END)

workflow = graph.compile()
