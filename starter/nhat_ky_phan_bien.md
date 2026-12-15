# Nhật ký giữ – sửa – loại bỏ (Phần C, mức AI-2)

**Họ tên** Lê Minh Trí  
**Mã sinh viên** N25DTCN063

## 1. Phản biện từng hàm

| Hàm | Trường hợp thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi hai sự cố liên tiếp và ghi khi nhật ký đủ 3 dòng | `test_em_note_dung_thu_tu`, `test_em_note_nhat_ky_day` | Hai dòng bị đảo thứ tự. Khi đầy, dòng mới nhất đang có bị loại. | **Sửa** | Thay `room.log.appendleft(text)` bằng `room.log.append(text)` để ghi ở phải. | Dòng cũ nhất bị loại khi đầy. Các dòng còn lại đúng thứ tự từ cũ đến mới. |
| `peek_next` | Xem đầu hàng khi chưa có ai | `test_em_peek_hang_rong` | Truy cập `room.waiting[0]` gây `IndexError: deque index out of range`. | **Sửa** | Kiểm tra hàng rỗng trước khi đọc phần tử đầu. | Trả `None` khi rỗng. Hàng có người thì trả mã đầu tiên và giữ nguyên hàng. |
| `move_all_to_backup` | Chuyển hàng hai lần liên tiếp và tăng n từ 25.000 lên 100.000 | `test_em_chuyen_hai_lan` và bảng ở mục 2 | Đúng thứ tự nhưng thời gian tăng gần bậc hai. | **Loại bỏ cách làm cũ** | Bản gốc chép sang list rồi lặp `queue.pop(0)`. Dùng `room.waiting.popleft()` để đưa từng mã vào list kết quả. | Chuyển đúng thứ tự, lần hai trả `[]`, thời gian O(n). |
| `waiting_position` | Tìm đầu, giữa, cuối, mã vắng và hàng rỗng | `test_waiting_position`, `test_em_vi_tri_rong_va_giua` | Vị trí bắt đầu từ 1. Mã vắng trả `None`. | **Giữ** | Vòng lặp duyệt trực tiếp deque và dừng khi tìm thấy. | Các test đều đạt. Xấu nhất O(n), bộ nhớ phụ O(1). |

### Minh chứng về thứ tự nhật ký

Với `log_size=3`, ba dòng ban đầu theo thứ tự là `DEN HV2001`, `VAO HV2001`, `DEN HV2002`. Ghi thêm `SU_CO HV2001` cho hai kết quả sau.

| Phiên bản | `list(room.log)` |
|---|---|
| AI gốc | `['SU_CO HV2001', 'DEN HV2001', 'VAO HV2001']` |
| Sau sửa | `['VAO HV2001', 'DEN HV2002', 'SU_CO HV2001']` |

## 2. Đo thời gian chuyển hàng

Dùng `timeit`, lấy trung vị của 5 lần đo độc lập, mỗi lần gọi hàm đúng một lần. Mỗi lần đo đều tạo lại phòng trong `setup` vì thao tác chuyển làm rỗng hàng chờ. Thời gian tạo dữ liệu được loại khỏi phép đo. Mã thí sinh lặp sau 10.000 lượt để giữ định dạng HV và 4 chữ số.

Tỉ lệ bằng thời gian của dòng hiện tại chia cho thời gian ở dòng ngay trước. Hai phiên bản được đo trên máy cá nhân với Python 3.15.2, Windows.

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---:|---:|---:|---:|---:|
| 25.000 | 30,147 | — | 0,672 | — |
| 50.000 | 121,388 | 4,03× | 1,669 | 2,48× |
| 100.000 | 486,784 | 4,01× | 3,181 | 1,91× |

Khi n tăng gấp 4, thời gian bản AI bằng 16,15 lần và thời gian bản sửa bằng 4,74 lần mức ban đầu.

Mỗi lần lấy phần tử đầu list, các phần tử còn lại phải dịch lên. Lấy hết n người phải dịch tổng cộng `(n - 1) + ... + 1 + 0 = n(n - 1)/2` tham chiếu, nên tốn O(n²). Với deque, mỗi `popleft()` tốn O(1). Mỗi lần thêm vào cuối list kết quả tốn O(1) khấu hao. Cả lượt chuyển tốn O(n) thời gian và O(n) bộ nhớ cho kết quả.

## 3. Kết quả kiểm thử

Lệnh chạy trong thư mục chứa các tệp là `python -m pytest -q test_ai_phong_thi.py`.

| Thời điểm | Kết quả |
|---|---|
| Chỉ chạy bốn test đi kèm mã AI | `4 passed` |
| Thêm năm test, chạy trên mã AI gốc | `3 failed, 6 passed` |
| Chạy cùng chín test sau khi sửa | `9 passed` |

**Vì sao bốn test ban đầu đều xanh?** Test nhật ký chỉ kiểm tra sự có mặt và số dòng, còn test xem đầu hàng chỉ thử khi có người. Test chuyển ba người kiểm tra đúng thứ tự nhưng chưa đo chi phí khi hàng dài.

## 4. Sử dụng AI

Sau khi gửi đề bài và liên kết bộ khởi đầu, câu lệnh đã gửi là

> giúp tôi làm bài tập này nếu bắt viết code thì viết ra đây để tôi copy bỏ vào từng file cần viết cũng như sửa file cũng sửa lại tất cả ra để copy bỏ vào và ban đầu phải tải những file nào thì bỏ ra đây để tôi tải về

Trong phần C, AI hỗ trợ đọc mã gốc, bổ sung test, sửa hàm, viết tệp đo, chạy kiểm thử và soạn nhật ký.

**Điểm phản biện và bằng chứng**

“4 test xanh chưa đủ vì bỏ sót thứ tự nhật ký và hàng rỗng.”

Em không đồng ý với việc dùng `appendleft` chỉ vì muốn đọc dòng mới nhất ở vị trí 0. Đề quy định ghi dòng mới ở bên phải. Hai test về `note` cho thấy bản gốc đảo thứ tự và làm mất `DEN HV2002` khi nhật ký đầy. `test_em_peek_hang_rong` còn phát hiện `IndexError` khi kết quả cần trả về là `None`. Sau khi sửa, cả ba test này đều đạt.
