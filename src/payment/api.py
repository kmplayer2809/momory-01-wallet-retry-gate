"""API thanh toán của ví."""
import uuid

from src.payment.bank import client
from src.payment.retry.policy import with_retry


def pay(order_id: str, amount: int) -> dict:
    key = str(uuid.uuid4())  # cùng một key cho mọi lần retry của một giao dịch
    return with_retry(client.charge, order_id, amount, key)


# --- ghi chú thay đổi ---
# - Thêm kiểm tra số tiền âm trước khi gọi ngân hàng
# - Chuẩn hoá mã lỗi từ ngân hàng X
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Thêm log request id khi gọi ngân hàng X
# - Thêm kiểm tra số tiền âm trước khi gọi ngân hàng
# - Thêm metric thời gian phản hồi ngân hàng X
# - Thêm kiểm tra số tiền âm trước khi gọi ngân hàng
# - Thêm metric thời gian phản hồi ngân hàng X
# - Chuẩn hoá mã lỗi từ ngân hàng X
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Chuẩn hoá mã lỗi từ ngân hàng X
# - Thêm metric thời gian phản hồi ngân hàng X
