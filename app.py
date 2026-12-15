import gradio as gr
from pypdf import PdfReader
from docx import Document
import torch
from unsloth import FastLanguageModel

MODEL_PATH = "./lora_adapter"

print("Loading KodaDuo Trade Lawyer AI...")
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=MODEL_PATH,
    max_seq_length=2048,
    load_in_4bit=True,
)
FastLanguageModel.for_inference(model)

SYSTEM_PROMPT = (
    "You are KodaDuo International Trade AI Lawyer, specialized in cross-border "
    "commercial contracts, UN CISG, and Incoterms 2020. Provide structured, precise legal audits."
)

def run_inference(user_prompt):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt}
    ]
    inputs = tokenizer.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=True, return_tensors="pt"
    ).to("cuda" if torch.cuda.is_available() else "cpu")

    outputs = model.generate(input_ids=inputs, max_new_tokens=768, temperature=0.2)
    return tokenizer.decode(outputs[0][inputs.shape[-1]:], skip_special_tokens=True)

def audit_contract(text_input, pdf_file):
    contract_text = text_input.strip()
    if pdf_file is not None:
        reader = PdfReader(pdf_file.name)
        extracted = "\n".join([page.extract_text() or "" for page in reader.pages])
        contract_text = extracted[:3000]

    if not contract_text:
        return "Please enter a contract clause or upload a PDF file."

    prompt = (
        "Analyze this international trade contract clause under UN CISG and Incoterms 2020. "
        "Provide Risk Score (0-100), Red Flags, and a Redline Rewrite in the user's language:\n\n"
        f"{contract_text}"
    )
    return run_inference(prompt)

def generate_contract_docx(seller, buyer, goods, value, incoterms, payment):
    prompt = (
        f"Draft a complete, legally binding International Sales Contract under UN CISG and Incoterms 2020.\n"
        f"Seller: {seller}\nBuyer: {buyer}\nGoods: {goods}\nValue: {value}\n"
        f"Incoterms 2020: {incoterms}\nPayment Terms: {payment}"
    )
    contract_body = run_inference(prompt)

    doc = Document()
    doc.add_heading("INTERNATIONAL SALES CONTRACT (UN CISG COMPLIANT)", level=1)
    for line in contract_body.split("\n"):
        if line.strip():
            doc.add_paragraph(line)

    output_path = "KodaDuo_International_Contract.docx"
    doc.save(output_path)
    return contract_body, output_path

with gr.Blocks(theme=gr.themes.Soft(), title="KodaDuo | Trade Lawyer AI") as demo:
    gr.Markdown("# ⚖️ KodaDuo — Trade Lawyer AI\n**100% Privacy-First International Contract Auditor (UN CISG & Incoterms 2020)**")

    with gr.Tab("🔍 Contract Risk Audit"):
        with gr.Row():
            with gr.Column():
                txt_in = gr.Textbox(lines=8, label="Contract Clause (EN / JA / UZ / RU)", placeholder="Clause 4.2: Delivery EXW Shenzhen, 100% prepayment...")
                pdf_in = gr.File(label="Or Upload Contract PDF", file_types=[".pdf"])
                audit_btn = gr.Button("Analyze Risks", variant="primary")
            with gr.Column():
                audit_out = gr.Markdown(label="Legal Audit Result")
        audit_btn.click(audit_contract, inputs=[txt_in, pdf_in], outputs=audit_out)

    with gr.Tab("📄 Contract Generator (.docx)"):
        with gr.Row():
            with gr.Column():
                seller_in = gr.Textbox(label="Seller", value="Tokyo Robotics Co., Ltd (Japan)")
                buyer_in = gr.Textbox(label="Buyer", value="Tashkent Tech Trade LLC (Uzbekistan)")
                goods_in = gr.Textbox(label="Goods & Quantity", value="Industrial CNC Controllers (10 units)")
                val_in = gr.Textbox(label="Contract Value", value="USD 150,000")
                inco_in = gr.Dropdown(["EXW", "FCA", "FOB", "CIF", "CIP", "DAP", "DDP"], label="Incoterms 2020", value="CIP")
                pay_in = gr.Textbox(label="Payment Terms", value="Irrevocable L/C at sight")
                gen_btn = gr.Button("Generate Contract (.docx)", variant="primary")
            with gr.Column():
                gen_text_out = gr.Markdown(label="Generated Contract")
                gen_file_out = gr.File(label="Download Word (.docx)")
        gen_btn.click(generate_contract_docx, inputs=[seller_in, buyer_in, goods_in, val_in, inco_in, pay_in], outputs=[gen_text_out, gen_file_out])

demo.launch()
