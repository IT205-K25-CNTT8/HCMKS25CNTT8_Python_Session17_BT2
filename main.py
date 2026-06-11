import functools

# ====== DATA ======
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


# ====== FUNCTION 1 ======
def show_labels():
    """
    Hiển thị tem nhãn sản phẩm
    """
    print("--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {code} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"

    for item in product_list:
        parts = item.split('-')

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue

        code, name, price, rating = parts

        if not price.isdigit():
            print(f"Bỏ qua sản phẩm {code} do giá không hợp lệ")
            continue

        data = {
            "code": f"{code:<10}",
            "name": f"{name:<20}",
            "price": f"{int(price):,}",
            "rating": rating
        }

        print(template.format_map(data))


# ====== FUNCTION 2 ======
def sort_products():
    """
    Sắp xếp theo rating giảm, giá tăng
    """

    def get_key(item):
        parts = item.split('-')

        if len(parts) != 4:
            return (0, float('inf'))

        price = parts[2]
        rating = parts[3]

        if not price.isdigit():
            return (0, float('inf'))

        return (-float(rating), int(price))

    product_list.sort(key=get_key)

    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for i, item in enumerate(product_list, 1):
        print(f"{i}. {item}")


# ====== FUNCTION 3 ======
def total_value():
    """
    Tính tổng giá trị kho bằng reduce
    """

    prices = [
        int(item.split('-')[2])
        for item in product_list
        if len(item.split('-')) == 4 and item.split('-')[2].isdigit()
    ]

    if not prices:
        print("Không có dữ liệu hợp lệ")
        return

    total = functools.reduce(lambda acc, x: acc + x, prices)

    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


# ====== MENU ======
def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                show_labels()
            case "2":
                sort_products()
            case "3":
                total_value()
            case "4":
                print("Đóng hệ thống...")
                break
            case _:
                print("Lựa chọn không hợp lệ")


# ====== RUN ======
main()