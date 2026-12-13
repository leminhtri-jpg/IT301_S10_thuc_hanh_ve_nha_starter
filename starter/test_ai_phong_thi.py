"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


def test_em_note_dung_thu_tu():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert list(room.log) == ["SU_CO HV2001", "SU_CO HV2002"]


def test_em_note_nhat_ky_day():
    room = ExamRoom(capacity=2, log_size=3)
    room.log.extend(["DEN HV2001", "VAO HV2001", "DEN HV2002"])
    note(room, "SU_CO HV2001")
    assert list(room.log) == ["VAO HV2001", "DEN HV2002", "SU_CO HV2001"]
    assert room.log.maxlen == 3


def test_em_peek_hang_rong():
    room = room_waiting([])
    assert peek_next(room) is None
    assert list(room.waiting) == []


def test_em_chuyen_hai_lan():
    room = room_waiting(["HV2003", "HV2001", "HV2002"])
    room.in_room.append("HV1001")
    room.log.append("VAO HV1001")
    assert move_all_to_backup(room) == ["HV2003", "HV2001", "HV2002"]
    assert list(room.waiting) == []
    assert move_all_to_backup(room) == []
    assert room.in_room == ["HV1001"]
    assert list(room.log) == ["VAO HV1001"]


def test_em_vi_tri_rong_va_giua():
    room = room_waiting([])
    assert waiting_position(room, "HV2001") is None
    room.waiting.extend(["HV2003", "HV2001", "HV2002"])
    assert waiting_position(room, "HV2001") == 2
    assert list(room.waiting) == ["HV2003", "HV2001", "HV2002"]
