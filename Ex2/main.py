"""Giao diện dòng lệnh cho Tiki Order Notices CLI."""

import sys
import time

from thong_bao import NoticeFeed, make_feed, parse_count

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def show_latest(feed):
    count = parse_count(input("Số thông báo: "))
    if count is None:
        print("Số lượng phải là số nguyên dương.")
        return
    for position, content in enumerate(feed.latest(count), 1):
        print(f"{position}. {content}")


def add_notice(feed):
    content = input("Nội dung: ").strip()
    if not 1 <= len(content) <= 60:
        print("Nội dung không hợp lệ. Nhập từ 1 đến 60 ký tự.")
        return
    feed.add_first(content)
    print(f"Đã thêm. Có {len(feed)} thông báo.")


def show_by_position(feed):
    try:
        position = int(input("Thứ tự: "))
    except (ValueError, TypeError):
        position = None
    if position is None or position < 1 or position > len(feed):
        print(f"Thứ tự không hợp lệ. Nhập từ 1 đến {len(feed)}.")
        return
    print(feed.get(position))


def elapsed_milliseconds(action):
    start = time.perf_counter_ns()
    action()
    return (time.perf_counter_ns() - start) / 1_000_000


def measure_add_first():
    print("n | list (ms) | danh sách liên kết (ms)")
    for size in (10000, 20000, 40000):
        list_values = []
        linked_feed = NoticeFeed()
        list_time = elapsed_milliseconds(lambda: [list_values.insert(0, index) for index in range(size)])
        linked_time = elapsed_milliseconds(lambda: [linked_feed.add_first(str(index)) for index in range(size)])
        print(f"{size} | {list_time:.2f} | {linked_time:.2f}")


def measure_get_positions():
    print("n | list (ms) | danh sách liên kết (ms)")
    for size in (2000, 4000, 8000):
        list_values = list(range(size))
        linked_feed = NoticeFeed()
        for index in range(size):
            linked_feed.add_first(str(index))
        positions = [1 + (index * (size - 1) // 199) for index in range(200)]
        list_time = elapsed_milliseconds(lambda: [list_values[position - 1] for position in positions])
        linked_time = elapsed_milliseconds(lambda: [linked_feed.get(position) for position in positions])
        print(f"{size} | {list_time:.2f} | {linked_time:.2f}")


def benchmark_menu():
    print("1. Thêm n phần tử vào đầu")
    print("2. Đọc 200 vị trí rải đều")
    choice = input("Chọn phép đo: ").strip()
    if choice == "1":
        measure_add_first()
    elif choice == "2":
        measure_get_positions()
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    feed = NoticeFeed(make_feed())
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    while True:
        print("1. Xem các thông báo mới nhất")
        print("2. Thêm thông báo")
        print("3. Xem thông báo theo thứ tự")
        print("4. Đo so sánh với list")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_latest(feed)
        elif choice == "2":
            add_notice(feed)
        elif choice == "3":
            show_by_position(feed)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
        print()


if __name__ == "__main__":
    main()
