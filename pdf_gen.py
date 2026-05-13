import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from num2words import num2words

def draw_header(c, width, height, invoice_data):
    # Border
    c.rect(20, 20, width - 40, height - 40)

    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2.0, height - 50, "SHIVSHAKTI ENTERPRISES")
    c.line(20, height - 60, width - 20, height - 60)

    # Address and GST
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, height - 80, "Kasarpal Goa Dodamarg Road,Latambarcem,Bicholim Goa")
    c.line(width - 150, height - 60, width - 150, height - 90)
    c.drawString(width - 140, height - 80, "GSTIN NO")
    c.setFont("Helvetica", 10)
    c.drawString(width - 70, height - 75, "30CJKP")
    c.drawString(width - 70, height - 85, "G5050K")
    c.drawString(width - 70, height - 95, "1ZE")
    c.line(20, height - 100, width - 20, height - 100)

    # Tax Invoice
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width / 2.0, height - 115, "TAX INVOICE")
    c.line(20, height - 125, width - 20, height - 125)

    # Document info
    c.setFont("Helvetica-Bold", 10)
    c.drawString(80, height - 140, "Document No.")
    c.line(200, height - 125, 200, height - 145)
    c.setFont("Helvetica", 10)
    c.drawString(220, height - 140, invoice_data.get('document_no', ''))
    c.line(300, height - 125, 300, height - 145)

    c.setFont("Helvetica-Bold", 10)
    c.drawString(310, height - 140, "State Code")
    c.line(380, height - 125, 380, height - 145)
    c.setFont("Helvetica", 10)
    c.drawString(410, height - 140, "30")
    c.line(450, height - 125, 450, height - 145)

    c.setFont("Helvetica-Bold", 10)
    c.drawString(460, height - 140, "Date")
    c.line(500, height - 125, 500, height - 145)
    c.setFont("Helvetica", 10)
    c.drawString(510, height - 140, invoice_data.get('date', datetime.now().strftime('%d.%m.%Y')))
    c.line(20, height - 145, width - 20, height - 145)

    # Client info and Seller info
    c.line(width - 200, height - 145, width - 200, height - 265)
    c.setFont("Helvetica", 10)
    c.drawCentredString(width - 100, height - 155, "BILL FORM")
    c.drawCentredString(width - 100, height - 165, "SHIVSHAKTI ENTERPRISES")
    c.line(width - 200, height - 170, width - 20, height - 170)

    c.drawString(40, height - 180, invoice_data.get('client_name', ''))
    c.drawString(40, height - 195, invoice_data.get('client_address', ''))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(width - 195, height - 185, f"Cont NO.:-{invoice_data.get('phone', '7972109088')}")
    c.drawString(width - 195, height - 200, "Email id :-")
    c.drawString(width - 195, height - 215, "shivshaktienterprises@gmail.com")
    c.line(20, height - 230, width - 20, height - 230)

    c.setFont("Helvetica", 10)
    c.drawString(25, height - 245, "GST")
    c.line(55, height - 230, 55, height - 250)
    c.drawString(65, height - 245, invoice_data.get('client_gst', ''))

    c.line(width - 200, height - 230, width - 200, height - 250)
    c.drawString(width - 190, height - 245, "Sale Type")
    c.line(width - 100, height - 230, width - 100, height - 250)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(width - 80, height - 245, "STATE")
    c.line(20, height - 250, width - 20, height - 250)
    c.line(20, height - 265, width - 20, height - 265)

def draw_table_header(c, width, height):
    y = height - 265
    c.setFont("Helvetica-Bold", 9)

    c.drawString(25, y - 15, "S")
    c.drawString(22, y - 25, "No.")
    c.line(40, y, 40, y - 40)

    c.drawCentredString(140, y - 20, "Product")
    c.line(240, y, 240, y - 40)

    c.drawString(242, y - 10, "HSN")
    c.drawString(242, y - 20, "COD")
    c.drawString(247, y - 30, "E")
    c.line(270, y, 270, y - 40)

    c.drawString(272, y - 15, "GST")
    c.drawString(272, y - 25, "RATE")
    c.line(300, y, 300, y - 40)

    c.drawString(305, y - 20, "Qty")
    c.line(325, y, 325, y - 40)

    c.drawString(330, y - 15, "Rate/")
    c.drawString(330, y - 25, "Price")
    c.line(360, y, 360, y - 40)

    c.drawString(362, y - 15, "Taxable")
    c.drawString(365, y - 25, "value")
    c.line(405, y, 405, y - 40)

    c.drawString(410, y - 20, "Amount")
    c.line(450, y, y - 20, y - 20)

    c.drawCentredString(475, y - 12, "CGST")
    c.drawCentredString(535, y - 12, "SGST")

    c.line(450, y, 450, y - 40)
    c.line(510, y, 510, y - 40)

    c.drawString(452, y - 35, "Rate")
    c.line(475, y - 20, 475, y - 40)
    c.drawString(477, y - 35, "Amount")

    c.drawString(512, y - 35, "Rate")
    c.line(535, y - 20, 535, y - 40)
    c.drawString(537, y - 35, "Amount")

    c.line(20, y - 40, width - 20, y - 40)

    return y - 40

def draw_table_rows(c, width, height, start_y, items):
    y = start_y
    c.setFont("Helvetica", 9)

    total_qty = 0
    total_taxable = 0
    total_amount = 0
    total_cgst = 0
    total_sgst = 0

    for i, item in enumerate(items, 1):
        c.drawString(25, y - 15, str(i))
        c.drawString(45, y - 15, str(item['name']))
        c.drawString(245, y - 15, str(item['hsn_code']))
        c.drawString(275, y - 15, f"{item['gst_rate']}%")
        c.drawString(310, y - 15, str(item['quantity']))
        c.drawString(330, y - 15, str(item['rate_price']))

        taxable_value = item['quantity'] * item['rate_price']
        c.drawString(365, y - 15, str(int(taxable_value)))

        # Amount calculation
        gst_fraction = item['gst_rate'] / 100.0
        cgst_rate = item['gst_rate'] / 2.0
        sgst_rate = item['gst_rate'] / 2.0

        cgst_amt = int(taxable_value * (cgst_rate / 100.0))
        sgst_amt = int(taxable_value * (sgst_rate / 100.0))

        item_total_amount = taxable_value + cgst_amt + sgst_amt

        c.drawString(410, y - 15, str(int(item_total_amount)))
        c.drawString(455, y - 15, f"{cgst_rate}%")
        c.drawString(480, y - 15, str(cgst_amt))
        c.drawString(515, y - 15, f"{sgst_rate}%")
        c.drawString(540, y - 15, str(sgst_amt))

        y -= 20
        c.line(20, y, width - 20, y)

        total_qty += item['quantity']
        total_taxable += taxable_value
        total_amount += item_total_amount
        total_cgst += cgst_amt
        total_sgst += sgst_amt

    # Fill rest of empty rows up to a certain point
    while y > 250:
        y -= 20
        c.line(20, y, width - 20, y)

    # Vertical lines for table
    c.line(40, start_y, 40, y)
    c.line(240, start_y, 240, y)
    c.line(270, start_y, 270, y)
    c.line(300, start_y, 300, y)
    c.line(325, start_y, 325, y)
    c.line(360, start_y, 360, y)
    c.line(405, start_y, 405, y)
    c.line(450, start_y, 450, y)
    c.line(475, start_y, 475, y)
    c.line(510, start_y, 510, y)
    c.line(535, start_y, 535, y)

    # Total row
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(140, y - 15, "Total")

    c.setFont("Helvetica", 10)
    c.drawString(310, y - 15, str(total_qty))
    c.drawString(365, y - 15, str(int(total_taxable)))
    c.drawString(410, y - 15, str(int(total_amount)))
    c.drawString(480, y - 15, str(int(total_cgst)))
    c.drawString(540, y - 15, str(int(total_sgst)))

    c.line(20, y - 20, width - 20, y - 20)

    # Vertical lines for total row
    c.line(300, y, 300, y - 20)
    c.line(325, y, 325, y - 20)
    c.line(360, y, 360, y - 20)
    c.line(405, y, 405, y - 20)
    c.line(450, y, 450, y - 20)
    c.line(510, y, 510, y - 20)

    return y - 20, total_taxable, total_cgst, total_sgst, total_amount

def draw_footer(c, width, height, start_y, total_taxable, total_cgst, total_sgst, total_amount):
    y = start_y
    c.setFont("Helvetica-Bold", 10)

    # Total amount in words
    c.drawCentredString(235, y - 15, "Total Amount In Word")
    c.line(450, y, 450, y - 20)

    # Summary Table Headers
    c.drawCentredString(510, y - 15, "Total Amount")
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    amount_in_words = num2words(total_amount, lang='en_IN').title() + " Rupees Only"
    c.setFont("Helvetica", 9)
    c.drawString(25, y - 15, amount_in_words)
    c.line(450, y, 450, y - 20)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(480, y - 15, "Amount")
    c.line(510, y, 510, y - 20)
    c.setFont("Helvetica", 10)
    c.drawString(520, y - 15, str(int(total_taxable)))
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    # Bank lines vs Summary lines
    # empty line 1
    c.line(450, y, 450, y - 20)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(480, y - 15, "CGST")
    c.line(510, y, 510, y - 20)
    c.setFont("Helvetica", 10)
    c.drawString(520, y - 15, str(int(total_cgst)))
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    # empty line 2
    c.line(450, y, 450, y - 20)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(480, y - 15, "SGST")
    c.line(510, y, 510, y - 20)
    c.setFont("Helvetica", 10)
    c.drawString(520, y - 15, str(int(total_sgst)))
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    # empty line 3
    c.line(450, y, 450, y - 20)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(480, y - 15, "IGST")
    c.line(510, y, 510, y - 20)
    c.setFont("Helvetica", 10)
    c.drawString(520, y - 15, "0")
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    # empty line 4 (bank details title)
    c.drawCentredString(235, y - 15, "Bank Details")
    c.line(450, y, 450, y - 20)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(480, y - 15, "Total Amount")
    c.line(510, y, 510, y - 20)
    c.setFont("Helvetica", 10)
    c.drawString(520, y - 15, str(int(total_amount)))
    c.line(20, y - 20, width - 20, y - 20)
    y -= 20

    # Bank Name
    c.setFont("Helvetica", 10)
    c.drawString(80, y - 15, "Bank Name A/H")
    c.drawCentredString(325, y - 15, "UNION BANK OF INDIA")
    c.line(200, y, 200, y - 60)
    c.line(450, y, 450, y - 60)
    c.line(20, y - 20, 450, y - 20)
    y -= 20

    # Bank A/C
    c.drawString(80, y - 15, "Bank A/C:-")
    c.drawCentredString(325, y - 15, "560371000712730")
    c.line(20, y - 20, 450, y - 20)

    c.drawCentredString(510, y - 15, "sign")
    y -= 20

    # Bank IFSC
    c.drawString(80, y - 15, "Bank ifsc")
    c.drawCentredString(325, y - 15, "UBIN0907642")
    # Bottom border handled by main rect


def generate_invoice(filepath, invoice_data, items):
    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    draw_header(c, width, height, invoice_data)
    start_y = draw_table_header(c, width, height)
    end_y, total_taxable, total_cgst, total_sgst, total_amount = draw_table_rows(c, width, height, start_y, items)
    draw_footer(c, width, height, end_y, total_taxable, total_cgst, total_sgst, total_amount)

    c.save()
    return filepath
