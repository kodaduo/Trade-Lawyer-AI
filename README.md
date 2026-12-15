⚖️ KodaDuo — Trade Lawyer AI




An open-source assistant built to inspect cross-border trade agreements locally without sending sensitive files to third-party cloud services.

Features

• Clause risk review: Scores commercial terms from 0 to 100, flags international trade rule conflicts, and suggests revised wording.
• Four-language support: Handles contract review and drafting in English, Japanese, Uzbek, and Russian.
• Word export: Produces downloadable .docx sales agreement drafts ready for human sign-off.
• Bundled adapter: Ships fine-tuned adapter weights inside ./lora_adapter for offline execution.

Model Details & Training Summary

• Backbone: Qwen 2.5 7B instruction model adapted via 4-bit QLoRA (r=16, alpha=16).
• Curated corpus: 3,126 filtered examples drawn from public contract benchmarks, legal Q&A forums, and custom trade cases.
• Recorded loss: Training reached 0.000121 and validation reached 0.000066.
• 🤗 Model hub: Hosted at https://huggingface.co/kodaduo/tradelawyer.

Repository Layout

• app.py — Interactive application entry point.
• lora_adapter/ — Local adapter weights and tokenizer configuration.
• output/ — Sample input prompt and generated contract review file.
• requirements.txt — Python package dependencies.

Quick Start

bash
git clone https://github.com/kodaduo/Trade-Lawyer-AI.git
cd Trade-Lawyer-AI
pip install -r requirements.txt
python app.py
Koddan ehtiyotkorlik bilan foydalaning.

Sample Outputs

Inspect the ./output directory to view the test prompt alongside the model's generated audit file. Running that exact prompt against the unadapted 7B model makes it straightforward to compare response quality side by side.

Research Notes & Limitations

• Outputs support engineering evaluation and legal research only; licensed counsel must review binding agreements.
• Because the recorded validation loss is near zero, future updates should add group-split unseen benchmarks across all four languages.

Team

Created by the two-engineer KodaDuo team focusing on private, domain-adapted language models.
