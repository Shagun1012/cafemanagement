import json

with open(r"C:\Users\hp\Desktop\allprojects\cafe\menu.json", "r") as file:
    menu = json.load(file)

print("Welcome to AROMA MOCHA")
print("Hello Sir/Madam")

order_placed = []

def find_item(item_name):
    for category,items in menu.items():
        for key in items:
            if key.lower() == item_name.lower():
                return{"name":key,"price":items[key],"category":category}
    return None

def main():
    while True:
        order = input("\n what do you like to order?(type 'done' to finish\n")
        if order.lower() =="done":
            break
        item = find_item(order)
        if item:
            quan = int(input(f"Enter the quantity of {item['name']}:"))
            item["quan"] = quan
            order_placed.append(item)
            print(f"Added {quan}X{order} to your order.")
        else:
            print("Sorry, the item is not available.")    
    
        print("---Order Bill---")
        money = 0
        for order in order_placed:
            total = order["price"]*order["quan"]
            money += total
            print(f"{order['name']}({order['category']})X{order['quan']} = {total}")
        print(f"Bill {money}")

main()