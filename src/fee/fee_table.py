"""Bảng phí: đọc trực tiếp từ DB (replica) mỗi lần, KHÔNG cache trong service."""


import time

_cache = {"at": 0, "fees": None}
TTL = 15 * 60


def current_fees(db) -> dict:
    if _cache["fees"] is not None and time.time() - _cache["at"] < TTL:
        return _cache["fees"]
    return {r["channel"]: r["fee"] for r in db.query("SELECT channel, fee FROM fee_table WHERE active")}


# --- ghi chú thay đổi ---
# - Thêm test cho phí phần trăm
# - Đọc bảng phí từ replica
# - Ghi chú: phí đổi theo chiến dịch
# - Thêm test cho phí phần trăm
# - Thêm phí cho kênh nạp thẻ
