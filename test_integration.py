import os
import db
import pdf_gen

def test_db():
    print("Testing DB operations...")
    # Add product
    db.add_product("ROYAL ASPIRA L159 20 LITERS", "3209", 18.0, 10963.0, 10)
    db.add_product("ROYAL ASPIRA L136 20 LITERS", "3209", 18.0, 10750.0, 5)

    products = db.get_all_products()
    assert len(products) >= 2

    p1 = db.get_product_by_name("ROYAL ASPIRA L159 20 LITERS")
    assert p1['quantity'] == 10
    assert p1['rate_price'] == 10963.0

    print("DB tests passed.")
    return products

def test_pdf_gen():
    print("Testing PDF Generation...")
    p1 = db.get_product_by_name("ROYAL ASPIRA L159 20 LITERS")
    p2 = db.get_product_by_name("ROYAL ASPIRA L136 20 LITERS")

    # Simulate adding to bill
    bill_items = []

    item1 = p1.copy()
    item1['quantity'] = 2
    bill_items.append(item1)

    item2 = p2.copy()
    item2['quantity'] = 1
    bill_items.append(item2)

    invoice_data = {
        'document_no': '355/25-26',
        'date': '23.12.2025',
        'client_name': "MAHINDRA HOLIDAY'S AND RESORT INDIA",
        'client_address': 'ASSONORA GOA',
        'client_gst': '30AAACM6469L1ZB',
        'phone': '7972109088'
    }

    filepath = "test_invoice.pdf"
    if os.path.exists(filepath):
        os.remove(filepath)

    pdf_gen.generate_invoice(filepath, invoice_data, bill_items)

    assert os.path.exists(filepath)
    print("PDF Generation test passed. Output:", filepath)

if __name__ == "__main__":
    if os.path.exists("stock.db"):
        os.remove("stock.db")
    db.init_db()
    test_db()
    test_pdf_gen()
    print("All integration tests passed!")
