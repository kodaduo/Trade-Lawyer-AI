# ⚖️ KodaDuo — Trade Lawyer AI (`Qwen2.5-7B-Legal`)

**KodaDuo Trade Lawyer AI** is an open-source, privacy-first Legal AI Assistant fine-tuned on **Qwen2.5-7B** to audit cross-border commercial contracts under **UN CISG** and **Incoterms 2020**. Engineered for enterprises requiring 100% on-premise data security without exposing confidential contracts to external cloud APIs.

## 🚀 Key Capabilities
- **Automated Contract Risk Audit (Red-Flag Detector):** Evaluates international trade clauses, assigns a **Risk Score (0–100)**, identifies UN CISG / Incoterms 2020 violations, and generates legally sound **Redline Rewrites**.
- **Multilingual Legal Reasoning:** Fluent contract analysis and drafting across **English, Japanese, Uzbek, and Russian**.
- **Automated `.docx` Contract Generator:** Drafts ready-to-sign UN CISG-compliant international sales agreements in Microsoft Word format.
- **Self-Contained LoRA Weights Included:** Fine-tuned LoRA adapter weights are included directly in `./lora_adapter` for immediate local deployment.

## 📊 Training & Evaluation Metrics
- **Base Architecture:** `Qwen/Qwen2.5-7B-Instruct` (4-bit QLoRA via Unsloth, `r=16`, `lora_alpha=16`)
- **Dataset:** 3,126 curated legal samples (`CUAD`, `Law StackExchange`, `LegalBench`, and custom `UN CISG / Incoterms 2020` multilingual cases)
- **Final Training Loss:** `0.000121`
- **Final Validation Loss:** `0.000066`

## 🛠 Quick Start
```bash
git clone https://github.com
cd Trade-Lawyer-AI
pip install -r requirements.txt
python app.py
```

## 👥 Authors — KodaDuo 
Built by **KodaDuo**, a two-engineer AI team focused on developing domain-specific, enterprise-grade AI agents.

**hugging face**
https://huggingface.co/kodaduo/tradelawyer
