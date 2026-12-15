# ⚖️ Trade Lawyer AI

[![🤗 Hub](https://shields.io🤗_Hub-Weights-FFD21E?style=for-the-badge)](https://huggingface.co)
[![Code](https://shields.io)](https://github.com)
[![Local](https://shields.io)](#run)

Private, on-device assistant for auditing global sales contracts and exporting Word drafts.

## Highlights

- Evaluates cross-border clauses on a 0–100 scale, spots trade-rule conflicts, and drafts revised wording.
- Works across English, Japanese, Uzbek, and Russian legal text.
- Generates sign-ready Word files without sending confidential deals to external servers.
- Ships local low-rank adapter weights for offline startup.

## Setup

- Base model: 7B instruction backbone adapted via 4-bit QLoRA (rank 16, alpha 16).
- Corpus: 3,126 filtered examples combining open legal sets and international sales cases.
- Recorded loss: 0.000121 on train and 0.000066 on validation.
- 🤗 Model page: https://huggingface.co

## Run Locally

Clone `https://github.com`, install the listed Python packages, and launch the local entry script.

## Included Files & Notes

- Adapter tensors sit inside the weights folder, while sample prompts and generated review files live in the results directory.
- Intended strictly for engineering tests and academic study rather than formal legal counsel; test on unseen deals to verify generalization.
- Built by a two-engineer team focused on private domain models.
