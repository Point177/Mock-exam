def filter_orders(orders: list, target_status: str) -> list:
    
    for order in orders:
        if order[0].startswith("#") and order[1] and order[2] > 0 and order[3] == target_status:
            return [order]
    else:
        return "Bunday status mavjud emas"

orders = [
    ("#101", "Aziz", 120, "new"),
    ("#102", "Laylo", 0, "new"),
    ("#103", "Jasur", 500, "processing"),
    ("A104", "Madina", 700, "new"),
    ("#105", "", 350, "delivered"),
    ("#106", "Kamola", 200, "delivered")
]

print(filter_orders(orders, "new"))
# Output: [("#101", "Aziz", 120, "new")]

print(filter_orders(orders, "delivered"))
# Output: [("#106", "Kamola", 200, "delivered")]
