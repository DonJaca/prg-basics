price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}
totValBefDisc = 0
totValAftDisc = 0
for key,value in price_list.items():
    print("Before discount: "+key,value)
    print("After discount: "+key,round(value*0.9,2))
    totValBefDisc+=value
    totValAftDisc+=round(value*0.9)

print(f"Total before discount: {round(totValBefDisc,2)}")
print(f"total after discount: {totValAftDisc}")