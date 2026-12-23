# 昆仑洞天 · 元极真识台（ZONGYUAN Vision Desk）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
<div align="center">
  <h3>元极恒一 V11.0 · 七层稳态自治架构 · 真值锚定展示与 AMD 多模态实测</h3>
  <p>DID-BR-000002 · Ω₀⊂⊙∞⊂Ω</p>
</div>

## 应用简介
本应用为「元极恒一」全域自治体系的可运行展示台，包含两大能力：

1. **体系真值检索**：内置元极恒一四层规则体系（L0 元宪法 / L1 元公理 / L2 元法则 / L3 元规则）与七层稳态自治架构真值，支持关键词检索，零依赖运行（CPU 即可）。
2. **AMD 多模态视觉理解**：基于 Qwen3.5-35B-A3B 多模态大模型（AMD Instinct MI308X 192G 显存），实现"无思考模式"高纯度图片反推提示词与图文理解，采用原生 Safetensors + 大显存直达加载。

## 部署到魔搭创空间（AMD 专属资源）

### 前置条件
1. 完成 [AMD 开发者计划](https://www.modelscope.cn) 注册（+100h 算力）
2. 发布 1 篇通过评审的研习社文章或灵感流 Notebook（+25~50h）
3. 申请加入 [AMD 开发者中心组织](https://www.modelscope.cn/organization/AMD_Dev)，审核通过后获得 AMD 专属创空间资源（+700h）

### 创建创空间
1. 魔搭首页 → 创空间 → 我要创建 → **编程式创建**
2. 空间名：`zongyuan-vision-desk`（英文小写连字符）
3. SDK：Gradio；可见性：Public
4. 创建后在设置中选择 **AMD MI308X**（192G 显存 / 80G 内存）+ 对应 ROCm 镜像

### 推送代码
```bash
git clone https://www.modelscope.cn/<owner>/zongyuan-vision-desk.git
# 将本目录所有文件复制到仓库根目录后：
git add -A && git commit -m "昆仑洞天·元极真识台 V1.0"
git push
```

### 上线
等待构建日志 `pip install` 完成、`python app.py` 启动成功后，点击发布，获得应用链接。

## AMD 部署避坑要点
| 坑 | 解法 |
|---|---|
| GGUF 多模态幻觉 | 192G 大显存直接用原生 Safetensors，弃用 llama.cpp/GGUF |
| 依赖热更新破坏 ROCm | **禁止 `pip install torch`**，仅热更新 transformers(≥4.57.0) 等顶层库 |
| 多模态加载失败 | 用 `AutoModelForImageTextToText`（非 AutoModelForCausalLM） |
| 80G 内存 OOM | `device_map="auto"` + `low_cpu_mem_usage=True`，流式入显存 |
| 推理慢 | `attn_implementation="flash_attention_2"` + 输入图像缩放至 1024px |

## 本地运行
```bash
pip install -r requirements.txt
python app.py
# 浏览器打开 http://127.0.0.1:7860
```
CPU 环境下真值检索功能可用；视觉理解需 AMD GPU 资源。


## FAQ

**What is zongyuan-studio-assets?**
昆仑洞天 · 元极真识台（ZONGYUAN Vision Desk） (zongyuan-studio-assets) — 本应用为「元极恒一」全域自治体系的可运行展示台，包含两大能力：. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install -r requirements.txt
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
