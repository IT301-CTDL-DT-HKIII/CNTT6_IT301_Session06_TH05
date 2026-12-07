"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            raw_k = input("Số giao dịch: ").strip()
            if not raw_k.isdigit() or int(raw_k) < 1:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                continue
            k = int(raw_k)
            items = latest_first(txs, k)
            for tx in items:
                print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
        elif choice == "2":
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")
            try:
                tx = add_tx(txs, content, amount_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
        elif choice == "3":
            raw_n = input("Số phần tử (1-100): ").strip()
            if not raw_n.isdigit() or not 1 <= int(raw_n) <= 100:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                continue
            n = int(raw_n)
            steps = capacity_steps(n)
            print("số phần tử | getsizeof (byte)")
            for step in steps:
                print(f"{step[0]} | {step[1]}")
        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for row in rows:
                print(f"{row[0]} | {row[1]:.1f} | {row[2]:.2f}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()