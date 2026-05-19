# 🏯 Chetan AI: Private Japanese Translation Agent

A privacy-first, enterprise-focused translation application specifically optimized for global supply chain, freight forwarding, and logistics operations. Powered natively on local infrastructure using Python, Streamlit, and local Large Language Models (LLMs) via Ollama.

---

## 👨‍💻 Developer Profile
* **Developer:** Chetan Singh Bisht
* **Role:** Logistics AI Consultant
* **Ancestry:** Uttarakhand, India
* **Mission:** Bridging the gap between frontier AI architecture and enterprise data compliance in international supply chains.

---

## 🚀 The Core Problem This Solves
In international logistics (e.g., Indo-Japan maritime and warehousing routes), businesses routinely handle highly sensitive information—including shipping manifests, route coordinates, customs clearances, and delivery logs. 

Uploading this data to public, cloud-hosted translation engines (like Google Translate or ChatGPT) poses significant compliance and data leakage risks. 

**Chetan AI solves this by keeping data 100% offline.** 

### Key Innovations:
1. **Zero Data Leakage:** Built natively on top of localized framework pipelines. Not a single string of data ever leaves the host machine.
2. **Context-Aware Supply Chain Processing:** Standard models translate domain terms literally. This agent utilizes specialized system prompting to correctly process logistics jargon like 'Nodes', 'Hubs', '3PL parameters', and transit timelines.
3. **Dynamic Tone Calibration:** Shifts translation outputs seamlessly into formal corporate Business Japanese (**Keigo**) or crisp conversational speech depending on the organizational target tier.

---

## 🛠️ Architecture Stack
* **Frontend Dashboard:** Python & Streamlit
* **Local Inference Engine:** Ollama Core Server
* **Quantized Language Model:** `qwen2.5:1.5b` (Optimized for deep multilingual capability and fast local execution with minimal RAM usage)

---

## ⚙️ Installation & Local Deployment Guide

To deploy this private agent station on your machine, follow these simple setup steps:

### Prerequisite 1: Install Ollama
Download and run the official installer for your operating system from [Ollama's Official Website](https://ollama.com). Ensure the engine is running in your background system tray.

### Prerequisite 2: Pull the Specialized Model
Open your terminal (PowerShell / Command Prompt) and download the optimized 1.5B Qwen model layer:
```bash
ollama pull qwen2.5:1.5b
```

### Prerequisite 3: Clone and Setup Python Virtual Environment
1. Clone or download this project directory to your local drive.
2. Install the necessary lightweight dependencies using pip:
```bash
python -m pip install streamlit ollama
```

### Prerequisite 4: Boot up the Agent Workspace
Navigate into your project directory via terminal and execute the Streamlit boot string:
```bash
python -m streamlit run app.py
```
*Your system will automatically open an isolated dashboard instance inside your default web browser at `http://localhost:8501`.*

---

## 🛡️ License & Data Privacy Statement
This software is provided under an open framework model. All system queries, text arrays, and structural generations process locally inside your host machine's hardware memory (RAM/VRAM). **No internet connection is required or established during the translation pipeline lifecycle.**

---
*Secure Local AI Solution for Japanese Business Operations | Powered by Chetan AI*
