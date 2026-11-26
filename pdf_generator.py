"""
PDF Generator for CliniSure:
Produces an academic, hospital-grade patient-friendly PDF report with
Explainable AI (XAI) Source Grounding and Readability Benchmarks.
"""

from fpdf import FPDF
from datetime import datetime
from typing import Dict, Any

class PatientReportPDF(FPDF):
    def header(self):
        self.set_fill_color(13, 71, 161)  # Deep Navy Blue
        self.rect(0, 0, 210, 18, 'F')
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 4)
        self.cell(0, 10, "CliniSure | Explainable Patient Health Literacy Report", align="L")
        self.ln(12)

    def footer(self):
        self.set_y(-16)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(130, 130, 130)
        self.cell(0, 4, "CliniSure Clinical Communication System. Review all findings with your physician.", align="C")
        self.ln(4)
        self.cell(0, 4, f"Page {self.page_no()}", align="C")

def _clean_text(text: str) -> str:
    """Replaces unsupported unicode symbols with safe equivalents for standard PDF fonts."""
    if not text:
        return ""
    replacements = {
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "--", "\u2022": "*", "µ": "u", "•": "*",
        "≥": ">=", "≤": "<=", "°": " deg"
    }
    for orig, rep in replacements.items():
        text = text.replace(orig, rep)
    cleaned = []
    for char in text:
        try:
            char.encode("latin-1")
            cleaned.append(char)
        except UnicodeEncodeError:
            cleaned.append(" ")
    return "".join(cleaned)

def create_patient_pdf(data: Dict[str, Any], baseline_eval: Dict[str, Any] = None) -> bytes:
    """Generates formatted PDF bytes from structured clinical simplification data."""
    pdf = PatientReportPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    title = _clean_text(data.get("report_title", "Clinical Diagnostic Summary"))
    triage = _clean_text(data.get("triage_status", "Attention Needed"))
    summary = _clean_text(data.get("plain_summary", ""))

    # Report Title
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(0, 8, title)
    pdf.ln(8)

    # Date & Status Box
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(95, 6, f"Generated: {datetime.now().strftime('%d %B %Y')}")
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(180, 83, 9)
    pdf.cell(95, 6, f"Triage Status: {triage}", align="R")
    pdf.ln(7)

    # Readability Metric Box if available
    if baseline_eval:
        simp = baseline_eval.get("simplified", {})
        fkgl = simp.get("flesch_grade_level", "N/A")
        fre = simp.get("flesch_reading_ease", "N/A")
        grade_drop = baseline_eval.get("grade_reduction", 0)

        pdf.set_fill_color(240, 249, 255)
        pdf.set_draw_color(186, 230, 253)
        pdf.rect(10, pdf.get_y(), 190, 8, 'DF')
        pdf.set_xy(12, pdf.get_y() + 1.5)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(3, 105, 161)
        pdf.cell(0, 5, f"Readability Benchmark: Grade {fkgl} Reading Level (Ease Score: {fre}/100) | Cognitive Load Reduced by {grade_drop} grade levels")
        pdf.ln(9)

    # Line Separator
    pdf.set_draw_color(226, 232, 240)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(4)

    # 1. Executive Summary Section
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(13, 71, 161)
    pdf.cell(0, 6, "1. Plain-Language Executive Summary")
    pdf.ln(6)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(190, 5, summary)
    pdf.ln(4)

    # 2. Key Findings & XAI Source Evidence Grounding
    findings = data.get("key_findings", [])
    if findings:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(13, 71, 161)
        pdf.cell(0, 6, "2. Isolated Lab Findings & XAI Source Evidence Grounding")
        pdf.ln(6)

        for item in findings:
            name = _clean_text(item.get("test_name", ""))
            val = _clean_text(item.get("value_found", ""))
            status = _clean_text(item.get("status", "Normal"))
            sev = _clean_text(item.get("severity_level", "Optimal"))
            meaning = _clean_text(item.get("meaning", ""))
            evidence = _clean_text(item.get("source_evidence_quote", ""))

            pdf.set_fill_color(245, 247, 250)
            pdf.set_font("Helvetica", "B", 9)
            pdf.set_text_color(30, 41, 59)
            pdf.cell(135, 5.5, f"  * {name} ({val})", fill=True)
            pdf.set_font("Helvetica", "B", 8.5)
            pdf.set_text_color(180, 83, 9)
            pdf.cell(55, 5.5, f"[{status} | {sev}]  ", align="R", fill=True)
            pdf.ln(6)

            pdf.set_font("Helvetica", "", 8.5)
            pdf.set_text_color(71, 85, 105)
            pdf.set_x(14)
            pdf.multi_cell(182, 4.5, meaning)

            if evidence:
                pdf.set_font("Helvetica", "I", 8)
                pdf.set_text_color(100, 116, 139)
                pdf.set_x(14)
                pdf.multi_cell(182, 4, f"Source Evidence: \"{evidence}\"")

            pdf.ln(1.5)
        pdf.ln(3)

    # 3. Clinical Food, Drug & OTC Safety Precautions (Watchdog)
    warnings = data.get("interaction_warnings", [])
    if warnings:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(13, 71, 161)
        pdf.cell(0, 6, "3. Clinical Food, Drug & OTC Safety Watchdog")
        pdf.ln(6)
        for w in warnings:
            title = _clean_text(w.get("title", ""))
            sev = _clean_text(w.get("severity", "Precaution"))
            cat = _clean_text(w.get("category", ""))
            desc = _clean_text(w.get("description", ""))
            action = _clean_text(w.get("actionable_precaution", ""))

            pdf.set_font("Helvetica", "B", 8.5)
            pdf.set_text_color(180, 83, 9)
            pdf.cell(0, 4.5, f"[{sev} - {cat}] {title}")
            pdf.ln(4.5)

            pdf.set_font("Helvetica", "", 8)
            pdf.set_text_color(71, 85, 105)
            pdf.set_x(14)
            pdf.multi_cell(182, 4, desc)

            pdf.set_font("Helvetica", "I", 8)
            pdf.set_text_color(15, 23, 42)
            pdf.set_x(14)
            pdf.multi_cell(182, 4, f"Precaution: {action}")
            pdf.ln(2)
        pdf.ln(2)

    # 4. Jargon Glossary
    glossary = data.get("jargon_glossary", [])
    if glossary:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(13, 71, 161)
        pdf.cell(0, 6, "4. Medical Jargon Glossary (Clinical Terms -> Plain Meaning)")
        pdf.ln(6)
        for g in glossary:
            term = _clean_text(g.get("medical_term", ""))
            definition = _clean_text(g.get("plain_meaning", ""))
            pdf.set_font("Helvetica", "", 8.5)
            pdf.set_text_color(51, 65, 85)
            pdf.multi_cell(190, 4.5, f"- {term}: {definition}")
            pdf.ln(1)
        pdf.ln(3)

    # 5. Questions for Doctor
    questions = data.get("doctor_questions", [])
    if questions:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(13, 71, 161)
        pdf.cell(0, 6, "5. Questions to Ask Your Doctor at Your Next Visit")
        pdf.ln(6)
        for i, q in enumerate(questions, 1):
            q_clean = _clean_text(q)
            pdf.multi_cell(190, 4.5, f"{i}. {q_clean}")
            pdf.ln(1)
        pdf.ln(3)

    # 6. Ethical Disclaimer
    pdf.set_fill_color(255, 247, 237)
    pdf.set_draw_color(251, 146, 60)
    pdf.rect(10, pdf.get_y(), 190, 16, 'DF')
    pdf.set_xy(12, pdf.get_y() + 2)
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(194, 65, 12)
    pdf.cell(0, 3.5, "CLINISURE HEALTHCARE AI ETHICAL NOTICE & DISCLAIMER:")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 7.5)
    pdf.set_text_color(154, 52, 18)
    pdf.multi_cell(186, 3.5, (
        "This document is an AI-assisted health literacy summary created to help patients understand complex terms. "
        "It does NOT constitute medical diagnosis, prescription advice, or a treatment plan. "
        "Always review laboratory values directly with a certified physician."
    ))

    return bytes(pdf.output())
