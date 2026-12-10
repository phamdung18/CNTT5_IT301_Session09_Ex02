"""Cấu trúc dữ liệu cho bảng thông báo đơn hàng Tiki."""


class Node:
    """Một node của danh sách liên kết đơn."""

    def __init__(self, content, next_node=None):
        self.content = content
        self.data = content
        self.next = next_node


def parse_count(value):
    """Đổi số lượng từ chuỗi sang số nguyên dương, sai thì trả None."""
    try:
        count = int(value)
    except (TypeError, ValueError):
        return None
    return count if count > 0 else None


def make_feed():
    """Tạo head của bảng mẫu, từ mới nhất tới cũ nhất."""
    contents = ("TK1003 đã xác nhận", "TK1001 đã giao", "TK1002 đã xác nhận", "TK1001 đang giao", "TK1001 đã xác nhận")
    head = None
    for content in reversed(contents):
        head = Node(content, head)
    return head


class NoticeFeed:
    """Danh sách liên kết đơn, head là thông báo mới nhất."""

    def __init__(self, head=None):
        self.head = head
        self.size = 0
        current = head
        while current is not None:
            self.size += 1
            current = current.next

    def __len__(self):
        return self.size

    def add_first(self, content):
        """Thêm ở đầu trong O(1), không duyệt danh sách."""
        self.head = Node(content, self.head)
        self.size += 1

    def latest(self, count):
        """Trả về tối đa count nội dung mới nhất."""
        result = []
        current = self.head
        while current is not None and len(result) < count:
            result.append(current.content)
            current = current.next
        return result

    def get(self, position):
        """Lấy nội dung ở vị trí 1-based."""
        if not isinstance(position, int) or isinstance(position, bool) or position < 1 or position > self.size:
            raise IndexError("Thứ tự không hợp lệ")
        current = self.head
        for _ in range(position - 1):
            current = current.next
        return current.content


def build_feed(size, prefix="Thông báo"):
    """Dựng feed benchmark; bước này nằm ngoài vùng bấm giờ."""
    feed = NoticeFeed()
    for index in range(size):
        feed.add_first(f"{prefix} {index}")
    return feed
