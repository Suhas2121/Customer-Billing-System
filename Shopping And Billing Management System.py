
## Product inventory

products = {
    101: {"name": "Laptop", "category": "Electronics", "price": 50000, "stock": 10},
    102: {"name": "Mouse", "category": "Electronics", "price": 500, "stock": 20},
    103: {"name": "Keyboard", "category": "Electronics", "price": 1200, "stock": 15},
    104: {"name": "Chair", "category": "Furniture", "price": 3000, "stock": 8},
    105: {"name": "Table", "category": "Furniture", "price": 5000, "stock": 5}
}


## Accepting Customer Purchases

purchased_products = []

customer_id = int(input("Customer ID: "))
name = input("Customer Name: ")
n = int(input("Number of products: "))

if n <= 0:
    print("Please enter a valid number of products.")
    exit()

if n > len(products):
    print(f"Number of products exceeds available inventory. Mr/Mrs. {name}, please enter a valid number of products.")
    exit()


## Store purchased products in a list

for i in range(n):

    product_id = int(input("Product ID: "))
    quantity = int(input("Quantity: "))

    if product_id not in products:
        print(f"Product ID {product_id} not found. Mr/Mrs. {name}, please enter a valid product ID.")
        exit()

    product = products[product_id]

    if quantity <= 0:
        print(f"Quantity must be greater than zero. Mr/Mrs. {name}, please enter a valid quantity.")
        exit()

    elif quantity <= product["stock"]:

        purchased_products.append({
            "id": product_id,
            "name": product["name"],
            "quantity": quantity,
            "price": product["price"]
        })

        products[product_id]["stock"] -= quantity

    else:
        print(f"Insufficient stock for {product['name']}. Available stock: {product['stock']}.")
        print(f"Order Status: Failed.")
        exit()

    
## Calculate individual product amounts

def calculate_amount(price, quantity):
    return price * quantity


#Identify product costs more than 1000
filtered_products = list(filter(lambda product: product["price"] > 1000, purchased_products))
## Generate customer bill

if purchased_products:

    print("\n" + "=" * 50)
    print("                  CUSTOMER BILL")
    print("=" * 50)

    print(f"Customer ID   : {customer_id}")
    print(f"Customer Name : {name}")

    print("-" * 50)
    print("PRODUCT DETAILS")
    print("-" * 50)


    ## Calculate total amount for each purchased product

    amounts = list(map(
        lambda product: calculate_amount(
            product["price"],
            product["quantity"]
        ),
        purchased_products
    ))


    ## Calculate grand total and display product details

    grand_total = 0

    for product, amount in zip(purchased_products, amounts):

        print(f"\nProduct Name : {product['name']}")
        print(f"Price        : ₹{product['price']:,}")
        print(f"Quantity     : {product['quantity']}")
        print(f"Amount       : ₹{amount:,}")

    from functools import reduce

    grand_total = reduce(lambda x, y: x + y, amounts)

    ## Display grand total

    print("\n" + "-" * 50)
    print(f"Total products purchased: {len(purchased_products)}")
    print(f"TOTAL AMOUNT: ₹{grand_total:,}")
    


## calculate discount based on grand total

    if grand_total >=10000:
        discount = 15
    elif grand_total >=5000 and grand_total <10000:
        discount = 10
    elif grand_total >=1000 and grand_total <5000:
        discount = 5
    else:
        discount = 0

    Discount = grand_total * (discount / 100)
    discounted_Amount = grand_total - Discount

## Display discount 
    
    print(f"Discount     : {discount}%")
    print(f"Discounted Amount: ₹{discounted_Amount:,}")


# Adding GST of 18% to the discounted amount
    GST = discounted_Amount * 18/100
    final_amount = discounted_Amount + GST

# Display GST
    print(f"GST (18%)    : ₹{GST:,}")

# Display final amount
    print("\n" + "=" * 50)
    print(f"FINAL PAYABLE AMOUNT: ₹{final_amount:,}")
    print("=" * 50 )




    print("\n" + "-" * 50)
    print(f"Thank you, Mr/Mrs. {name}, for shopping with us!")
    print("              VISIT AGAIN!")
    print("-" * 50)

    print("\n" + "=" * 50)


else:
    print("\nNo products purchased. No bill generated.")



# most expensive product purchased
    most_expensive_product = max(purchased_products, key=lambda x: x["price"])
    print(f"Most Expensive Product Purchased: {most_expensive_product['name']}")

# least expensive product purchased
    least_expensive_product = min(purchased_products, key=lambda x: x["price"])
    print(f"Least Expensive Product Purchased: {least_expensive_product['name']}")

# number of products purchased
    print(f"Total Number of Products Purchased: {len(purchased_products)}")

# Unique product categories purchased

    unique_categories = set(products[product["id"]]["category"] for product in purchased_products)
    print(f"Unique Product Categories Purchased: {', '.join(unique_categories)}")


print([product["quantity"] for product in purchased_products])