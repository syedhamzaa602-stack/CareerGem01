from fpdf import FPDF

def generate_pdf(student_name, universities):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "CareerGem University Recommendations", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Student: {student_name}", ln=True)

    for idx, uni in enumerate(universities, start=1):
        pdf.ln(8)
        pdf.set_font("Arial", "B", 13)
        pdf.cell(0, 10, f"{idx}. {uni['name']} ({uni['country']})", ln=True)

        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 8, 
            f"Tuition: {uni['tuition_per_year']}\n"
            f"Scholarship: {uni['max_scholarship']}\n"
            f"Acceptance Chance: {uni['acceptance_probability']}\n"
            f"Estimated Cost: {uni['estimated_total_cost']}\n"
            f"Website: {uni['website']}"
        )

    return pdf
