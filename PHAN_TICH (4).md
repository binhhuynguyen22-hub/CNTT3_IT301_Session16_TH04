# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng     | Dữ liệu nhập (kiểu)        | Kết quả in ra khi hợp lệ                                            | Thông báo trong các bẫy                                                                |
| ------------- | -------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| 1. Xem thứ tự | Không nhập                 | `<stt>. <MÃ> \| <NHÓM> \| ghế <GHẾ>` (rỗng → `Không còn khách chờ`) | Không sửa list gốc; đủ 3 khóa xếp                                                      |
| 2. Check-in   | `ticket, group, seat: str` | `Đã check-in <MÃ>` (chuẩn hóa hoa/nhóm)                             | Vé/nhóm/ghế sai hoặc trùng → `Lỗi: <thông báo>` đúng theo đề                           |
| 3. Mời khách  | `k_text: str`              | `Mời lên máy bay: <MÃ>, ...` (xóa khỏi list chờ)                    | `k` ngoài `1..n`/chữ → `Lỗi: Số khách phải từ 1 đến <n>`; rỗng → `Không còn khách chờ` |
| 4. Thoát      | `choice: str`              | `Còn <n> khách chờ. Tạm biệt!`                                      | Ngoài `1-4` → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`                    |

## 2. Luồng chương trình

1. Khởi tạo `passengers = make_passengers()`, lặp vô hạn đọc `choice` (`1–4`).
2. `1`: gọi `boarding_order`, in từng dòng (hoặc `Không còn khách chờ`).
3. `2`: nhập vé, nhóm, ghế → `check_in` trong `try/except ValueError`.
4. `3`: nếu còn khách thì nhập `k` → `board` trong `try/except ValueError`.
5. `4`: in số khách còn chờ, `Tạm biệt!` và thoát. Khác: báo nhập `1–4`.

## 3. Khóa so sánh ba tiêu chí

```python
_boarding_key(p) = (group_rank(p[1]), -row, letter)
```
- `group_rank`: `0` (Hỗ trợ đặc biệt) < `1` (SkyBoss) < `2` (Thường).
- `-row`: lấy số âm để **hàng lớn đứng trước** (ví dụ `-31 < -12`) trong phép so sánh tăng dần của tuple.
- `letter`: chữ ghế tăng dần (`'A' < 'F'`).

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

- **Giải thuật:** B1: chép `copied = [p[:] for p in passengers]`. B2: với `i = 1..n-1`, lấy `item = copied[i]`, `item_key = _boarding_key(item)`, `j = i - 1`. B3: khi `j >= 0` và `_boarding_key(copied[j]) > item_key`, dịch `copied[j]` sang `copied[j+1]`, giảm `j`. B4: gán `copied[j+1] = item`. B5: trả `copied`.

```mermaid
flowchart LR
    S(["Bắt đầu"]) --> C["Chép list"]
    C --> L{"i < len?"}
    L -- "Không" --> E(["Trả copied"])
    L -- "Có" --> W["Dịch phần tử khóa > item_key sang phải"]
    W --> I["Chèn item vào j+1"]
    I --> L
```

- **Chạy tay trên 6 khách mẫu** (ban đầu: `['VJ1001', 'VJ1002', 'VJ1003', 'VJ1004', 'VJ1005', 'VJ1006']`):

| `i` | Khách chèn (khóa)      | List sau khi chèn                                              | Vị trí |
| --- | ---------------------- | -------------------------------------------------------------- | ------ |
| 1   | `VJ1002` `(1, -2, A)`  | `['VJ1002', 'VJ1001', 'VJ1003', 'VJ1004', 'VJ1005', 'VJ1006']` | 0      |
| 2   | `VJ1003` `(2, -31, F)` | `['VJ1002', 'VJ1003', 'VJ1001', 'VJ1004', 'VJ1005', 'VJ1006']` | 1      |
| 3   | `VJ1004` `(0, -18, B)` | `['VJ1004', 'VJ1002', 'VJ1003', 'VJ1001', 'VJ1005', 'VJ1006']` | 0      |
| 4   | `VJ1005` `(2, -31, A)` | `['VJ1004', 'VJ1002', 'VJ1005', 'VJ1003', 'VJ1001', 'VJ1006']` | 2      |
| 5   | `VJ1006` `(1, -1, C)`  | `['VJ1004', 'VJ1002', 'VJ1006', 'VJ1005', 'VJ1003', 'VJ1001']` | 2      |
