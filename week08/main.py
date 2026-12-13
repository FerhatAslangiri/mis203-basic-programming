from cafe import CATEGORIES, Order
from storage import (
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def handle_menu(menu):
    for item in menu.values():
        print(item)


def handle_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    existing_orders = load_orders()
    order_id = len(existing_orders) + 1
    order = Order(order_id, customer)

    while True:
        code_input = input("Item code (or done): ").strip()
        if code_input.lower() == "done":
            break

        code = code_input.upper()
        if code not in menu:
            print("Unknown code.")
            continue

        item = menu[code]
        qty_input = input("Quantity: ").strip()
        try:
            quantity = int(qty_input)
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        if not order.add(item, quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        print(f"Added: {quantity} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        item_count = sum(items.values())
        print(f"{order_id} | {customer} | {item_count} items | {total:.2f} TRY")


def handle_report(menu):
    orders = load_orders()
    num_orders = len(orders)
    revenue = round(sum(o[3] for o in orders), 2)
    avg_order = round(revenue / num_orders, 2) if num_orders > 0 else 0.0

    sold_by_code = {}
    sold_by_category = {cat: 0 for cat in CATEGORIES}

    for _, _, items, _ in orders:
        for code, qty in items.items():
            sold_by_code[code] = sold_by_code.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                sold_by_category[cat] = sold_by_category.get(cat, 0) + qty

    if sold_by_code:
        best_code, best_qty = max(sold_by_code.items(), key=lambda pair: pair[1])
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_str = f"{best_name} ({best_qty})"
    else:
        best_seller_str = "none"

    low_stock_items = [
        f"{item.name} ({item.stock})"
        for item in menu.values()
        if item.stock < 5
    ]
    low_stock_str = ", ".join(low_stock_items) if low_stock_items else "none"

    report_lines = [
        f"Orders: {num_orders}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        f"Best seller: {best_seller_str}",
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        report_lines.append(f"  {cat}: {sold_by_category.get(cat, 0)}")
    report_lines.append(f"Low stock: {low_stock_str}")

    for line in report_lines:
        print(line)

    write_report(report_lines)
    print("Report saved to data/report.txt")


def main():
    menu = load_menu()
    if menu is None:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("\nmenu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            handle_menu(menu)
        elif command == "order":
            handle_order(menu)
        elif command == "history":
            handle_history()
        elif command == "report":
            handle_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
