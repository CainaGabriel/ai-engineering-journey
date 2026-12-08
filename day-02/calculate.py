products = ["Keyboard", "Mouse", "Monitor"]

def remove_product(products):
    index = int(input("Product index: "))

    if index < 0 or index >= len(products):
        print("Invalid index.")
    else:
        if 0 <= index < len(products):
            products.pop(index)
            print("Product removed.")

def count_products(products):
    return len(products)

def remove_product(products):
    index = int(input("Product index: "))

    if index < 0 or index >= len(products):
        print("Invalid index.")
    else:
        products.pop(index)
        print("Product removed.")

if total := count_products(products) > 0:
    print(f"Total products: {total}")
else:
    print("No products available.")