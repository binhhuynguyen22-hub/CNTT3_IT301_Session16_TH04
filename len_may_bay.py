"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    clean = text.strip().upper()
    if len(clean) < 2 or len(clean) > 3:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text, letter = clean[:-1], clean[-1]
    if (
        not (row_text.isascii() and row_text.isdigit())
        or row_text.startswith("0")
        or letter not in "ABCDEF"
    ):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if not (1 <= row <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    clean = name.strip().lower()
    for idx, group in enumerate(GROUPS):
        if group.lower() == clean:
            return idx
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    norm_ticket = ticket.strip().upper()
    if (
        len(norm_ticket) != 6
        or not norm_ticket.startswith("VJ")
        or not (norm_ticket[2:].isascii() and norm_ticket[2:].isdigit())
    ):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    if any(p[0].upper() == norm_ticket for p in passengers):
        raise ValueError(f"Hành khách đã check-in: {norm_ticket}")

    norm_group = GROUPS[group_rank(group)]
    row, letter = parse_seat(seat)
    norm_seat = f"{row}{letter}"
    if any(p[2].upper() == norm_seat for p in passengers):
        raise ValueError(f"Ghế {norm_seat} đã có người")

    passengers.append([norm_ticket, norm_group, norm_seat])
    return norm_ticket


def _boarding_key(passenger):
    """Khóa xếp 3 tiêu chí: hạng nhóm tăng, hàng ghế giảm (-row), chữ ghế tăng."""
    row, letter = parse_seat(passenger[2])
    return (group_rank(passenger[1]), -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    copied = [p[:] for p in passengers]
    for i in range(1, len(copied)):
        item = copied[i]
        item_key = _boarding_key(item)
        j = i - 1
        while j >= 0 and _boarding_key(copied[j]) > item_key:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = item
    return copied


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    if not passengers:
        raise ValueError("Không còn khách chờ")
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}") from None
    if not (1 <= k <= len(passengers)):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    tickets = [p[0] for p in boarding_order(passengers)[:k]]
    picked = set(tickets)
    passengers[:] = [p for p in passengers if p[0] not in picked]
    return tickets
