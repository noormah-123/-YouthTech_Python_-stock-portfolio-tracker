import csv

# Hardcoded stock prices
stock_prices = {
    1: ("Apple", 180),
    2: ("Google", 2700),
    3: ("Amazon", 3500),
    4: ("Tesla", 700),
    5: ("Microsoft", 330)
}

# Show main menu
def show_main_menu():
    print("\n------ Stock Portfolio Tracker ------")
    print("1. Add Stock")
    print("2. View Portfolio Summary")
    print("3. Save Portfolio")
    print("4. Exit")

# Show stock options
def show_stock_options():
    print("\nAvailable Stocks:")
    for key, value in stock_prices.items():
        print(f"{key}. {value[0]} - ${value[1]}")

# Get stock name from number
def get_stock_by_number(number):
    return stock_prices.get(number, None)

# Dictionary to store user selections
user_portfolio = {}

# Main loop
while True:
    show_main_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        show_stock_options()
        try:
            stock_number = int(input("Select a stock number from the list: "))
            stock_data = get_stock_by_number(stock_number)
            if not stock_data:
                print("Invalid stock number.")
                continue
            quantity = int(input(f"Enter quantity for {stock_data[0]}: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        stock_name = stock_data[0]
        if stock_name in user_portfolio:
            user_portfolio[stock_name] += quantity
        else:
            user_portfolio[stock_name] = quantity

        print(f"{quantity} shares of {stock_name} added.\n")

    elif choice == '2':
        if not user_portfolio:
            print("Portfolio is empty.")
            continue

        print("\nStock\tQuantity\tPrice\tTotal")
        total_investment = 0
        for stock, qty in user_portfolio.items():
            price = next(val[1] for key, val in stock_prices.items() if val[0] == stock)
            total = price * qty
            total_investment += total
            print(f"{stock}\t{qty}\t\t${price}\t${total}")
        print(f"\nTotal Investment: ${total_investment}")

    elif choice == '3':
        if not user_portfolio:
            print("Nothing to save. Portfolio is empty.")
            continue

        print("\nChoose format to save:")
        print("1. Save as TXT")
        print("2. Save as CSV")
        save_choice = input("Enter choice (1 or 2): ")

        total_investment = 0

        if save_choice == '1':
            with open("portfolio.txt", "w") as file:
                file.write("Stock\tQuantity\tPrice\tTotal\n")
                for stock, qty in user_portfolio.items():
                    price = next(val[1] for key, val in stock_prices.items() if val[0] == stock)
                    total = price * qty
                    total_investment += total
                    file.write(f"{stock}\t{qty}\t\t${price}\t${total}\n")
                file.write(f"\nTotal Investment: ${total_investment}\n")
            print("Portfolio saved to portfolio.txt")

        elif save_choice == '2':
            with open("portfolio.csv", "w", newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(["Stock", "Quantity", "Price", "Total"])
                for stock, qty in user_portfolio.items():
                    price = next(val[1] for key, val in stock_prices.items() if val[0] == stock)
                    total = price * qty
                    total_investment += total
                    writer.writerow([stock, qty, price, total])
                writer.writerow([])
                writer.writerow(["Total Investment", "", "", total_investment])
            print("Portfolio saved to portfolio.csv")

        else:
            print("Invalid save option.")

    elif choice == '4':
        print("Exiting... Thank you!")
        break

    else:
        print("Invalid menu choice. Please select 1 to 4.")
