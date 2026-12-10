"""Kiểm tra nhanh sáu nhóm yêu cầu của bài Tiki."""

import sys
from thong_bao import NoticeFeed, make_feed, parse_count

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def check_make_feed():
    feed = NoticeFeed(make_feed())
    assert len(feed) == 5 and feed.get(1) == "TK1003 đã xác nhận"


def check_add_first():
    feed = NoticeFeed()
    feed.add_first("mới")
    assert feed.head.content == "mới" and len(feed) == 1


def check_latest():
    feed = NoticeFeed(make_feed())
    assert feed.latest(3) == ["TK1003 đã xác nhận", "TK1001 đã giao", "TK1002 đã xác nhận"]
    assert len(feed.latest(99)) == 5 and feed.latest(1) == ["TK1003 đã xác nhận"]


def check_get_and_errors():
    feed = NoticeFeed(make_feed())
    assert feed.get(5) == "TK1001 đã xác nhận"
    for position in (0, 6, "x"):
        try:
            feed.get(position)
        except IndexError:
            pass
        else:
            raise AssertionError("vị trí sai phải bị từ chối")


def check_parse_count():
    assert parse_count("3") == 3 and parse_count("0") is None and parse_count("x") is None


def check_benchmark_data():
    feed = NoticeFeed()
    for index in range(100):
        feed.add_first(str(index))
    assert feed.get(100) == "0"


if __name__ == "__main__":
    checks = (check_make_feed, check_add_first, check_latest, check_get_and_errors, check_parse_count, check_benchmark_data)
    for number, check in enumerate(checks, 1):
        check()
        print(f"Mục {number}: đạt")
