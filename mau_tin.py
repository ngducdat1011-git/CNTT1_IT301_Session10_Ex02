"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""
def matches(open_ch, close_ch):
    # Chỉ chấp nhận đúng ba cặp ngoặc.
    return (open_ch, close_ch) in (("(", ")"), ("[", "]"), ("{", "}"))


def is_balanced(template):
    # Kiểm tra dấu ngoặc bằng ngăn xếp.
    stack = []
    for ch in template:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            # Đóng thừa: không có dấu mở để ghép cặp.
            if not stack:
                return False

            top = stack.pop()
            # Lệch cặp: dấu đóng không khớp dấu mở gần nhất.
            if not matches(top, ch):
                return False

    # Mở thừa: còn dấu mở chưa được đóng khi hết chuỗi.
    return len(stack) == 0


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]
    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)
