def main():
    total = 0
    while True:
        try: 
            item = input("Product Name (or 'done'): ")
            if item == 'done':
                break 
            
            #define price and quantity so the math works
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))

            total += price * quantity      
        except ValueError:
            print("Please enter a number!")
    print(f"Total: ${total:,.2f}")
main()