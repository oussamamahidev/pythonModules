import sys

if __name__ == "__main__":
    args = sys.argv
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}

    for arg in args[1:]:
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name, qty_str = parts[0], parts[1]
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            qty = int(qty_str)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue
        inventory[item_name] = qty

    if inventory:
        print(f"Got inventory: {inventory}")

        items_list = list(inventory.keys())
        print(f"Item list: {items_list}")

        total_qty = sum(inventory.values())
        print(f"Total quantity of the {len(inventory)} items: {total_qty}")

        for item in inventory.keys():
            pct = round(inventory[item] / total_qty * 100, 1)
            print(f"Item {item} represents {pct}%")

        most = items_list[0]
        least = items_list[0]
        for item in items_list:
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

        inventory.update({"magic_item": 1})
        print(f"Updated inventory: {inventory}")
    else:
        print("No valid items provided.")
