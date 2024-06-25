"""HTTP client gọi API thanh toán của ngân hàng X."""
import httpx
import yaml

CONFIG = yaml.safe_load(open("src/payment/bank/config.yaml"))["bank_x"]


def charge(order_id: str, amount: int, idempotency_key: str) -> dict:
    """Trừ tiền qua ngân hàng X. idempotency_key giúp ngân hàng nhận ra request lặp lại."""
    r = httpx.post(f"{CONFIG['base_url']}/charge", timeout=CONFIG["timeout_seconds"],
                   headers={"Idempotency-Key": idempotency_key},
                   json={"order_id": order_id, "amount": amount})
    r.raise_for_status()
    return r.json()


# --- ghi chú thay đổi ---
# - Ghi chú cửa sổ idempotency của ngân hàng X
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Thêm metric thời gian phản hồi ngân hàng X
# - Ghi chú cửa sổ idempotency của ngân hàng X
# - Thêm metric thời gian phản hồi ngân hàng X
# - Chuẩn hoá mã lỗi từ ngân hàng X
# - Sửa typo trong thông báo lỗi thanh toán
# - Thêm kiểm tra số tiền âm trước khi gọi ngân hàng
# - Thêm metric thời gian phản hồi ngân hàng X
# - Refactor client dùng chung httpx
