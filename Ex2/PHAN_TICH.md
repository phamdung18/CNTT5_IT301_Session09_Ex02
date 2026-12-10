# Phân tích và thiết kế — Tiki Order Notices CLI

## 1. Mô hình dữ liệu và luồng

`Node` lưu nội dung và con trỏ `next`. `NoticeFeed` chỉ giữ `head` và `size`; `head` là thông báo mới nhất. Các hàm nghiệp vụ không gọi `input()` hoặc `print()`.

Luồng: tạo feed mẫu; lặp in menu; chức năng 1 đọc `k`, kiểm tra số nguyên dương rồi duyệt tối đa `k` node; chức năng 2 kiểm tra nội dung 1–60 ký tự rồi gọi `add_first`; chức năng 3 kiểm tra vị trí `1..size` rồi đi qua node để đọc; chức năng 4 mở menu đo, dựng dữ liệu trước khi bấm giờ và chỉ đo thao tác cần so sánh; chức năng 5 kết thúc. Lựa chọn sai báo lỗi và quay lại vòng lặp.

| Chức năng | Input/output | Bẫy |
|---|---|---|
| Xem mới nhất | `k`, in tối đa k dòng đánh số từ 1 | k không dương/không phải số nguyên: `Số lượng phải là số nguyên dương.`; k lớn hoặc feed rỗng xử lý tự nhiên |
| Thêm | Nội dung, in tổng mới | Rỗng/dài hơn 60: `Nội dung không hợp lệ. Nhập từ 1 đến 60 ký tự.` |
| Xem thứ i | i, in nội dung | Ngoài `1..size`, chữ, số thực: `Thứ tự không hợp lệ. Nhập từ 1 đến size.` |
| Đo | Menu 1 hoặc 2, in bảng thời gian | Menu phụ/chính sai: `Lựa chọn không hợp lệ.` |

## 2. Big-O

| Thao tác | Python list | Danh sách liên kết đơn |
|---|---:|---:|
| Thêm đầu một phần tử | O(n) | O(1) |
| Đọc vị trí i | O(1) | O(i) |
| Xem k phần tử đầu | O(min(k,n)) | O(min(k,n)) |

`list.insert(0, x)` phải dời các phần tử cũ sang phải. `add_first` chỉ tạo node, nối node vào head và tăng size, không duyệt danh sách. Ngược lại, linked list phải đi qua i-1 node để đọc vị trí i.

## 3. Số đo tham khảo trên máy chạy bài

Chương trình dựng dữ liệu đối chứng ngoài vùng tính giờ và dùng `perf_counter_ns()`. Thời gian thay đổi theo máy; bảng dưới là một lần chạy tham khảo (ms):

### Thêm vào đầu

| n | list | liên kết | Tỷ lệ list | Tỷ lệ liên kết |
|---:|---:|---:|---:|---:|
| 10000 | 14.31 | 2.81 | — | — |
| 20000 | 57.78 | 6.51 | 4.04x | 2.32x |
| 40000 | 238.22 | 13.14 | 4.12x | 2.02x |

Tổng chuỗi chèn đầu của list tăng gần O(n²), còn linked list tăng gần O(n), phù hợp Big-O; sai khác do hằng số và tải máy.

### Đọc 200 vị trí rải đều

| n | list | liên kết | Tỷ lệ list | Tỷ lệ liên kết |
|---:|---:|---:|---:|---:|
| 2000 | 0.01 | 3.20 | — | — |
| 4000 | 0.01 | 7.23 | ~1.0x* | 2.26x |
| 8000 | 0.01 | 16.48 | ~1.0x* | 2.28x |

List gần như hằng số nhưng số quá nhỏ nên bị ảnh hưởng bởi độ phân giải đồng hồ (`*` là tỷ lệ sau khi làm tròn). Linked list tăng gần gấp đôi khi n gấp đôi, phù hợp tổng chi phí O(n) của 200 vị trí rải đều.

## 4. Kết luận

Màn hình nhận trạng thái mới và luôn hiển thị đầu bảng nên dùng danh sách liên kết đơn: thêm đầu O(1), không dời hàng chục nghìn phần tử. Màn hình cần nhảy trực tiếp đến thông báo thứ i nên dùng Python list vì đọc chỉ số O(1). Nếu Tiki cần cả hai, có thể dùng cấu trúc lai hoặc thêm chỉ mục/cache; không có cấu trúc đơn nào đồng thời tối ưu tuyệt đối cho cả hai thao tác.
