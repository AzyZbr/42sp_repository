import sys


def ft_inventory_system() -> None:
    inventory = {}

    print("=== Inventory System Analysis ===")

    for argument in sys.argv[1:]:
        colon_index = -1
        colon_count = 0
        index = 0

        while index < len(argument):
            if argument[index] == ":":
                colon_index = index
                colon_count += 1
            index += 1

        if colon_count != 1:
            print(f"Error - invalid parameter '{argument}'")
            continue

        item = argument[:colon_index]
        quantity_text = argument[colon_index + 1:]

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            quantity = int(quantity_text)
        except ValueError as error:
            print(f"Quantity error for '{item}': {error}")
            continue

        inventory[item] = quantity

    print(f"Got inventory: {inventory}")

    items = list(inventory.keys())
    print(f"Item list: {items}")

    if len(items) == 0:
        return

    total_quantity = sum(inventory.values())

    print(
        f"Total quantity of the {len(items)} items: "
        f"{total_quantity}"
    )

    if total_quantity == 0:
        return

    for item in inventory:
        percentage = round(
            inventory[item] / total_quantity * 100,
            1
        )
        print(
            f"Item {item} represents "
            f"{percentage}%"
        )

    most_item = items[0]
    least_item = items[0]

    for item in items:
        if inventory[item] > inventory[most_item]:
            most_item = item

        if inventory[item] < inventory[least_item]:
            least_item = item

    print(
        f"Item most abundant: {most_item} "
        f"with quantity {inventory[most_item]}"
    )

    print(
        f"Item least abundant: {least_item} "
        f"with quantity {inventory[least_item]}"
    )

    inventory.update({"magic_item": 1})

    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
