def say_hello():
    print("Hello, world!")  
    print("Welcome to the Python lesson.")

say_hello()

def greet(name):
    print(f"Hello, {name}!")
    print("Nice to meet you.")  

greet("Alice")
greet("Bob")
greet("Charlie")    


def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)   

def compute_total(price, tax_rate=.0625):
    tax = price * tax_rate
    print(tax)
    return price + tax

print(compute_total(100))
print(compute_total(100, 0.08))

