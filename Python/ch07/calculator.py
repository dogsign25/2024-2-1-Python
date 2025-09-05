# calculator.py
def calculate_discounted_price(original_price, discount_percent):
    discounted_price = original_price * (1 - discount_percent / 100)
    return discounted_price

def calculate_tax(price, tax_rate):
    tax_amount = price * (tax_rate / 100)
    return tax_amount
