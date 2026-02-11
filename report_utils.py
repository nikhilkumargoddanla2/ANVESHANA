from fpdf import FPDF

import re

def clean_text(text):
    # Remove emojis and non-latin characters
    text = re.sub(r'[^\x00-\x7F]+', '', text)

    replacements = {
        "—": "-", "–": "-", "’": "'",
        "“": '"', "”": '"', "•": "-"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text


def generate_pdf(text, path):
    pdf = FPDF()
    pdf.set_auto_page_break(True, 15)
    pdf.add_page()
    pdf.set_font("Arial", size=11)

    for line in clean_text(text).split("\n"):
        pdf.multi_cell(180, 8, line)

    pdf.output(path)
