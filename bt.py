"""
QUAN LY DON HANG - AGENT ORDER

Tac gia: Student
Mo ta:
    He thong quan ly don hang dai ly su dung
    List chua Dictionary va lap trinh ham.
"""


def input_non_empty(message):
    """
    Nhap chuoi khong duoc rong.
    """
    while True:
        value = input(message).strip()

        if value:
            return value

        print("[Loi]: Du lieu khong duoc de trong!")


def input_positive_integer(message):
    """
    Nhap so nguyen duong.
    """
    while True:

        try:
            value = int(input(message))

            if value > 0:
                return value

            print("[Loi]: Gia tri phai lon hon 0!")

        except ValueError:
            print("[Loi]: Vui long nhap so nguyen hop le!")


def display_menu():
    """
    Hien thi menu chinh.
    """
    print("\n" + "=" * 50)
    print("         QUAN LY DON HANG - AGENT ORDER")
    print("=" * 50)
    print("1. Xem danh sach don hang hien co")
    print("2. Tao moi don hang dai ly")
    print("3. Cap nhat trang thai thanh toan")
    print("4. Tinh tong doanh thu & chiet khau")
    print("5. Thoat chuong trinh")
    print("=" * 50)


def display_orders(orders):
    """
    Chuc nang 1:
    Hien thi danh sach don hang.
    """

    print("\n--- DANH SACH DON HANG DAI LY ---")

    if not orders:
        print("He thong hien chua co don hang nao!")
        return

    print("-" * 75)

    print(
        f"{'MA DON':<10}"
        f"{'TEN DAI LY':<25}"
        f"{'GIA TRI(VND)':>18}"
        f"{'TRANG THAI':>20}"
    )

    print("-" * 75)

    for order in orders:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:>18,}"
            f"{order['status']:>20}"
        )

    print("-" * 75)


def add_order(orders):
    """
    Chuc nang 2:
    Them moi don hang.
    """

    print("\n--- TAO MOI DON HANG ---")

    order_id = input_non_empty(
        "Nhap ma don hang: "
    ).upper()

    for order in orders:

        if order["id"].upper() == order_id:

            print(
                "[Loi]: Ma don hang nay da ton tai "
                "trong he thong! (ERR-01)"
            )

            return False

    agency_name = input_non_empty(
        "Nhap ten dai ly: "
    )

    price = input_positive_integer(
        "Nhap gia tri don hang (VND): "
    )

    new_order = {
        "id": order_id,
        "name": agency_name,
        "price": price,
        "status": "Unpaid"
    }

    orders.append(new_order)

    print(
        f"[Thanh cong]: Don hang "
        f"{order_id} da duoc tao thanh cong!"
    )

    return True


def update_payment_status(orders):
    """
    Chuc nang 3:
    Cap nhat trang thai thanh toan.
    """

    print("\n--- CAP NHAT TRANG THAI THANH TOAN ---")

    order_id = input_non_empty(
        "Nhap ma don hang can cap nhat: "
    ).upper()

    for order in orders:

        if order["id"].upper() == order_id:

            print(
                f"Tim thay don hang cua: "
              f"{order['name']} "
                f"(Gia tri: {order['price']:,})"
            )

            if order["status"] == "Paid":

                print(
                    "[Loi]: Don hang nay da duoc "
                    "thanh toan truoc do! (ERR-04)"
                )

                return False

            order["status"] = "Paid"

            print(
                f"[Thanh cong]: Don hang "
                f"{order_id} da duoc cap nhat "
                f"trang thai DA THANH TOAN!"
            )

            return True

    print(
        f"[Loi]: Khong tim thay don hang nao "
        f"co ma [{order_id}]! (ERR-03)"
    )

    return False


def calculate_revenue(orders):
    """
    Chuc nang 4:
    Tinh doanh thu va chiet khau.

    Returns:
        tuple:
        (
            total_revenue,
            discount_rate,
            discount_amount
        )
    """

    total_revenue = sum(
        order["price"]
        for order in orders
        if order["status"] == "Paid"
    )

    if total_revenue >= 100_000_000:
        discount_rate = 5
    else:
        discount_rate = 0

    discount_amount = (
        total_revenue * discount_rate / 100
    )

    return (
        total_revenue,
        discount_rate,
        discount_amount
    )


def show_finance_report(orders):
    """
    Hien thi bao cao tai chinh.
    """

    total, rate, discount = (
        calculate_revenue(orders)
    )

    print("\n--- BAO CAO TAI CHINH DOANH NGHIEP ---")

    print(
        f"+ Tong doanh thu thuc te "
        f"(Da thanh toan): {total:,.0f} VND"
    )

    print(
        f"+ Ty le chiet khau ap dung: "
        f"{rate}%"
    )

    print(
        f"+ So tien chiet khau dai ly "
        f"nhan lai: {discount:,.0f} VND"
    )


def main():
    """
    Ham dieu phoi chuong trinh.
    """

    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:

        display_menu()

        try:
            choice = int(
                input(
                    "Moi chon chuc nang (1-5): "
                )
            )

        except ValueError:

            print(
                "[Loi]: Vui long nhap so tu 1 den 5!"
            )

            continue

        if choice == 1:

            display_orders(orders)

        elif choice == 2:

            add_order(orders)

        elif choice == 3:

            update_payment_status(orders)

        elif choice == 4:

            show_finance_report(orders)

        elif choice == 5:

            print("\nCam on ban da su dung he thong!")
            print("Dang thoat chuong trinh...")

            break

        else:

            print(
                "[Loi]: Lua chon khong hop le!"
            )


if __name__ == "__main__":
main()
