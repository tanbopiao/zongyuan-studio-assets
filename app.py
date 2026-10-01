# -*- coding: utf-8 -*-
"""
昆仑洞天 · 元极真识台 (ZONGYUAN Vision Desk) V1.0
元极恒一 V11.0 体系真值检索 + AMD MI308X 多模态视觉理解
DID-BR-000002 · Ω₀⊂⊙∞⊂Ω
"""
import json, os, re

import gradio as gr

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "truth_seed.json")

# ---------- Tab 1: 体系真值检索 ----------
def load_truth():
    with open(DATA, "r", encoding="utf-8") as f:
        return json.load(f)

TRUTH = load_truth()

def build_index():
    """展平为 (层级, 条目) 列表"""
    idx = []
    for layer, items in TRUTH["rule_layers"].items():
        for it in items:
            idx.append((layer, it))
    for layer, items in TRUTH["seven_layers"].items():
        idx.append((layer, items))
    return idx

INDEX = build_index()

def search_truth(keyword, top_k=10):
    kw = (keyword or "").strip().lower()
    if not kw:
        return [(l, t) for l, t in INDEX[:top_k]]
    hits = []
    for layer, text in INDEX:
        if kw in text.lower():
            hits.append((layer, text))
    return hits[:top_k] if hits else [("未命中", "未找到包含「%s」的真值条目，可尝试：宪法/公理/法则/规则/架构/主备/确权" % keyword)]

def render_truth(keyword):
    rows = search_truth(keyword)
    md = "## 检索结果\n\n"
    for layer, text in rows:
        md += f"- **[{layer}]** {text}\n"
    return md

# ---------- Tab 2: AMD 多模态视觉理解 ----------
MODEL = None
PROCESSOR = None
MODEL_ID = "Qwen/Qwen3.5-35B-A3B"

def ensure_model():
    global MODEL, PROCESSOR
    if MODEL is not None:
        return True
    try:
        import torch
        if not torch.cuda.is_available():
            return False
        from transformers import AutoModelForImageTextToText, AutoProcessor
        MODEL = AutoModelForImageTextToText.from_pretrained(
            MODEL_ID,
            device_map="auto",
            low_cpu_mem_usage=True,
            attn_implementation="flash_attention_2",
            torch_dtype=torch.bfloat16,
        )
        PROCESSOR = AutoProcessor.from_pretrained(MODEL_ID)
        return True
    except Exception as e:
        print("[model] init failed:", e)
        return False

def chat_with_image(image, prompt):
    if image is None:
        return "请先上传一张图片。"
    if not ensure_model():
        return "当前环境无可用 GPU（需 AMD MI308X 192G 显存资源）。\n请将应用部署到 AMD 专属创空间后使用本功能。"
    try:
        from PIL import Image
        img = Image.open(image).convert("RGB")
        img.thumbnail((1024, 1024))  # 约束视觉输入分辨率，显著降低推理耗时
        msgs = [{"role": "user", "content": [{"type": "image", "image": img}, {"type": "text", "text": prompt or "请详细描述这张图片的内容。"}]}]
        text = PROCESSOR.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        inputs = PROCESSOR(text=[text], images=[img], return_tensors="pt")
        out = MODEL.generate(**inputs, max_new_tokens=1024)
        return PROCESSOR.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
    except Exception as e:
        return f"推理失败: {str(e)[:300]}"

# ---------- 界面 ----------
def build_ui():
    with gr.Blocks(title="昆仑洞天 · 元极真识台") as demo:
        gr.Markdown("# 昆仑洞天 · 元极真识台\n**元极恒一 V11.0** · DID-BR-000002 · 真值检索 + AMD 多模态实测")
        with gr.Tab("体系真值检索"):
            kw = gr.Textbox(label="关键词（如：宪法 / 公理 / 主备 / 确权）", placeholder="输入关键词检索元极恒一规则体系")
            btn = gr.Button("检索", variant="primary")
            out = gr.Markdown()
            btn.click(render_truth, inputs=kw, outputs=out)
            gr.Examples([["宪法"], ["公理"], ["主备"], ["确权"], ["巡检"]], inputs=kw, outputs=out, fn=render_truth)
        with gr.Tab("AMD 多模态理解"):
            img = gr.Image(type="filepath", label="上传图片")
            pr = gr.Textbox(label="指令", value="请详细描述这张图片的内容，并反推可用于复现的提示词。")
            go = gr.Button("理解", variant="primary")
            res = gr.Textbox(label="结果", lines=10)
            go.click(chat_with_image, inputs=[img, pr], outputs=res)
    return demo

if __name__ == "__main__":
    build_ui().launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
