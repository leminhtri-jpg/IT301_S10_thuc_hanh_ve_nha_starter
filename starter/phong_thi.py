from collections import deque


class ExamRoom:
    """Một phòng thi: hàng chờ vào phòng, danh sách đang thi, nhật ký giới hạn số dòng."""

    def __init__(self, capacity, log_size=5):
        self.capacity = capacity                # số chỗ trong phòng
        self.waiting = deque()                  # hàng chờ: đầu hàng ở bên trái
        self.in_room = []                       # mã đang thi, theo thứ tự vào phòng
        self.log = deque(maxlen=log_size)       # nhật ký: dòng cũ ở trái, dòng mới ở phải


def arrive(room, code):
    """Thêm thí sinh vào cuối hàng chờ."""
    room.waiting.append(code)
    room.log.append(f"DEN {code}")


def rejoin(room, code):
    """Đưa thí sinh rớt mạng trở lại đầu hàng chờ."""
    if code not in room.in_room:
        return False

    room.in_room.remove(code)
    room.waiting.appendleft(code)
    room.log.append(f"LAI {code}")
    return True


def admit(room):
    """Cho thí sinh vào theo thứ tự chờ cho đến khi hết chỗ."""
    admitted = []

    while room.waiting and len(room.in_room) < room.capacity:
        code = room.waiting.popleft()
        room.in_room.append(code)
        admitted.append(code)
        room.log.append(f"VAO {code}")

    return admitted


def finish(room, code):
    """Ghi nhận nộp bài nếu thí sinh đang thi."""
    if code not in room.in_room:
        return False

    room.in_room.remove(code)
    room.log.append(f"NOP {code}")
    return True


def recent_log(room, k):
    """Đọc tối đa k dòng từ mới đến cũ, giữ nguyên nhật ký."""
    result = []

    for line in reversed(room.log):
        if len(result) >= k:
            break
        result.append(line)

    return result


# Phần B: Độ phức tạp thời gian
ANSWERS = {
    "appendleft_deque": "O(1)",
    "insert_dau_list": "O(n)",
    "lay_het_bang_pop0": "O(n^2)",
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)

    for code in ["HV2001", "HV2002", "HV2003"]:
        arrive(room, code)

    print("vào phòng:", admit(room), "| chờ:", list(room.waiting))

    print("HV2002 rớt mạng:", rejoin(room, "HV2002"),
          "| chờ:", list(room.waiting),
          "| đang thi:", room.in_room)

    print("vào phòng:", admit(room),
          "| nộp HV2001:", finish(room, "HV2001"),
          "| nộp HV9999:", finish(room, "HV9999"))

    print("HV2003 rớt mạng:", rejoin(room, "HV2003"),
          "| vào phòng:", admit(room),
          "| đang thi:", room.in_room)

    print("nhật ký mới nhất:", recent_log(room, 2))

    print("cả nhật ký:", recent_log(room, 10))