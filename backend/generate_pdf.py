def create_pdf(application_id, full_name, passport_office, district, sex, address, dob, mobile, marital_status, spouse_name, father_name, mother_name):
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Passport Application Form", ln=True, align='C')
    pdf.ln(10)

    pdf.cell(200, 10, txt=f"Application ID: {application_id}", ln=True)
    pdf.cell(200, 10, txt=f"Full Name: {full_name}", ln=True)
    pdf.cell(200, 10, txt=f"Passport Office: {passport_office}", ln=True)
    pdf.cell(200, 10, txt=f"District: {district}", ln=True)
    pdf.cell(200, 10, txt=f"Sex: {sex}", ln=True)
    pdf.cell(200, 10, txt=f"Address: {address}", ln=True)
    pdf.cell(200, 10, txt=f"Date of Birth: {dob}", ln=True)
    pdf.cell(200, 10, txt=f"Mobile: {mobile}", ln=True)
    pdf.cell(200, 10, txt=f"Marital Status: {marital_status}", ln=True)
    if marital_status.lower() == "married":
        pdf.cell(200, 10, txt=f"Spouse Name: {spouse_name}", ln=True)
    pdf.cell(200, 10, txt=f"Father's Name: {father_name}", ln=True)
    pdf.cell(200, 10, txt=f"Mother's Name: {mother_name}", ln=True)

    pdf.output(f"application_{application_id}.pdf")
