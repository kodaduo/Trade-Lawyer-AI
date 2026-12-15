---
license: apache-2.0
base_model: Qwen/Qwen2.5-7B-Instruct
tags:
- legal
- international-trade
- cisg
- incoterms
- unsloth
- lora
- kodaduo
language:
- en
- ja
- uz
- ru
---

# ⚖️ KodaDuo — Trade Lawyer AI (`Qwen2.5-7B-Legal`)

**KodaDuo Trade Lawyer AI** is a domain-specific Legal AI model fine-tuned on **Qwen2.5-7B-Instruct** using QLoRA (Unsloth). It is engineered to audit cross-border commercial contracts under **UN CISG** and **Incoterms 2020**, detect financial/legal traps (**Red Flags**), assign a **Risk Score (0–100)**, and draft legally sound **Redline Rewrites**.

## 📊 Training & Evaluation Metrics
- **Base Model:** `Qwen/Qwen2.5-7B-Instruct`
- **Training Samples:** 3,126 curated legal records (`CUAD`, `Law StackExchange`, `LegalBench`, and custom `UN CISG / Incoterms 2020` multilingual cases)
- **Final Training Loss:** `0.000121`
- **Final Validation Loss:** `0.000066`

## 🚀 How to Use (Python)

```python
from unsloth import FastLanguageModel

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="kodaduo/Trade-Lawyer-AI-Qwen2.5-7B",
    max_seq_length=2048,
    load_in_4bit=True,
)
FastLanguageModel.for_inference(model)

messages = [
    {"role": "system", "content": "You are KodaDuo International Trade AI Lawyer, specialized in cross-border commercial contracts, UN CISG, and Incoterms 2020."},
    {"role": "user", "content": "Audit this clause: Delivery EXW Shenzhen, 100% prepayment before inspection."}
]

inputs = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_tensors="pt").to("cuda")
outputs = model.generate(input_ids=inputs, max_new_tokens=512, temperature=0.2)
print(tokenizer.decode(outputs[0][inputs.shape[-1]:], skip_special_tokens=True))
```

## 👥 Developed by KodaDuo AI Lab
- **hugging face repo:** [https://huggingface.co/kodaduo/tradelawyer](https://huggingface.co/kodaduo/tradelawyer)
