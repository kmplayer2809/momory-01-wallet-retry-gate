"""Chính sách retry khi ngân hàng X lỗi hoặc timeout."""
import time

import yaml

CONFIG = yaml.safe_load(open("src/payment/retry/config.yaml"))["retry"]


def with_retry(fn, *args, **kw):
    last = None
    for attempt in range(CONFIG["max_retries"]):
        try:
            return fn(*args, **kw)
        except Exception as e:  # timeout hoặc 5xx
            last = e
            time.sleep(CONFIG["backoff_seconds"])
    raise last


# --- ghi chú thay đổi ---
# - Thêm log request id khi gọi ngân hàng X
# - Refactor client dùng chung httpx
# - Chuẩn hoá mã lỗi từ ngân hàng X
# - Ghi chú cửa sổ idempotency của ngân hàng X
# - Thêm kiểm tra số tiền âm trước khi gọi ngân hàng
# - Refactor client dùng chung httpx
# - Thêm metric thời gian phản hồi ngân hàng X
# - Bắt lỗi 5xx tách khỏi lỗi 4xx
# - Thêm metric thời gian phản hồi ngân hàng X
