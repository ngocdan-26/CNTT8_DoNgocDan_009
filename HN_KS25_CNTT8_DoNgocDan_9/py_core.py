import re

raw_products = [ 
{"sku": "SP001", "name": "Áo thun livestream", "price": 250000, "stock": 50, "status": "active"}, 
{"sku": " sp002 ", "name": "Quần jean", "price": 450000, "stock": 30, "status": "active"}, 
{"sku": "SP003", "name": "Giày thể thao", "price": 1200000, "stock": 20, "status": "inactive"}, 
{"sku": "SP004", "name": "Váy công sở", "price": 680000, "stock": 15, "status": "sold_out"}, 
{"sku": "SP005", "name": "Kính mát", "price": 350000, "stock": 45, "status": "active"} 
]

def clean_and_validate_products(products):
    result = []

    pattern = r"^TCK\d{3,}$"

    for pro in products:
        code = pro["sku"].strip().upper()
        if re.match(pattern, code):
            pro["ticket_id"] = code
            result.append(pro)
    return result


def search_products(products, max_price, status=None):
    result = []

    for pro in products:
        if pro["price"] <= max_price:
            if status is None:
                result.append(pro)
            elif pro["status"] == status:
                result.append(pro)
    return result


def sort_tickets_by_price_asc(products):
    n = len(products)

    for i in range(n):
        for j in range(0, n - i - 1):
            if products[j]["price"] > products[j + 1]["price"]:
                products[j], products[j + 1] = products[j + 1], products[j]

    return products