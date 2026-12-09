items = ["pencil","pen", "colour pencils", "pouch"]
stock = [50, 86, 0, 75]
user_input = input("what you want to buy: ")
dct = dict(zip(items, stock))
if dct[user_input] == 0:
    print("out of stock")
    exit()
else:
    print("stock avalable")
