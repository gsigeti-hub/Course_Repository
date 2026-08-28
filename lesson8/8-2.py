def compute_total(price, tax_rate=.0625):
    tax = price * tax_rate

    print(tax)
    return price + tax  


print (compute_total(100))    
print (compute_total(100, .08))

