# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

Với mã cũ, matches("{", "]") trả về True, vì hàm chỉ kiểm tra riêng dấu mở có thuộc "([{" và dấu đóng có thuộc ")]}", không kiểm tra chúng có đúng cặp với nhau.

Sửa lại:
def matches(open_ch, close_ch):
    return (open_ch, close_ch) in (("(", ")"), ("[", "]"), ("{", "}"))
Chỉ ba cặp (), [], {} mới trả về True.

## 2. Chạy tay mẫu thiếu dấu đóng
Xét is_balanced("Đơn (dự kiến {ngay}") bằng mã cũ. Các ký tự không phải dấu ngoặc không làm thay đổi ngăn xếp

| Dấu ngoặc gặp được | Ngăn xếp sau dấu ngoặc |
|---|---|
| ( | ["("] |
| { | ["(", "{"] |
| } | ["("] |

Hết chuỗi, ngăn xếp còn ["("]. Mã cũ không kiểm tra ngăn xếp sau vòng lặp nên trả về True sai. Sau khi sửa, return len(stack) == 0 trả về False vì vẫn còn dấu mở (.

## 3. Chạy tay mẫu đóng thừa; cách sửa

Với is_balanced("Hoàn tiền) cho đơn {ma_don}"), khi gặp ) đầu tiên, ngăn xếp đang rỗng. Dòng top = stack.pop() gây IndexError: pop from empty list vì không thể lấy phần tử từ ngăn xếp rỗng.
Sửa bằng cách kiểm tra if not stack: return False trước khi gọi pop(). Mẫu đóng thừa khi đó được trả về False, không phát sinh ngoại lệ và các mẫu phía sau vẫn được kiểm tra.

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | if not matches(top, ch): return False |
| Đóng thừa | if not stack: return False trước stack.pop() |
| Mở thừa | return len(stack) == 0 sau vòng lặp |

## 5. Số lần push, pop; Big-O
Với mẫu dài n ký tự:
- push nhiều nhất n lần 
- pop nhiều nhất n lần và không thể nhiều hơn số lần push.
Mỗi ký tự được duyệt tối đa một lần; mỗi thao tác ngăn xếp có chi phí O(1). Vì vậy thời gian là O(n). Ngăn xếp có thể chứa tối đa n dấu mở nên bộ nhớ phụ là O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| "" (chuỗi rỗng) | Hợp lệ (True) | True |
| ([)] | Sai ngoặc (False) | False |
| )( | Sai ngoặc (False) | False |
| ({[]}) (ngoặc lồng sâu ba tầng) | Hợp lệ (True) | True |
| ((( (chỉ có dấu mở) | Sai ngoặc (False) | False |

## 7. Vì sao chỉ đếm số dấu mở và đóng là sai?
Mẫu ([)] có hai dấu mở và hai dấu đóng nên cách đếm cho rằng hợp lệ. Nhưng thứ tự đóng sai: khi gặp ), dấu mở gần nhất là [. Vì vậy cần dùng ngăn xếp để kiểm tra đúng thứ tự và đúng loại ngoặc.
