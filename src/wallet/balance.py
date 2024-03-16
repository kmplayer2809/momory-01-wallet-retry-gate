"""Số dư ví."""


def balance(db, wallet_id: str) -> int:
    return db.scalar("SELECT balance FROM wallets WHERE id = %s", wallet_id)


# --- ghi chú thay đổi ---
# - Sửa lỗi hiển thị số dư âm
# - Kiểm tra số tiền nạp tối đa
# - Sửa lỗi hiển thị số dư âm
# - Thêm trạng thái pending cho nạp tiền
# - Chuẩn hoá wallet_id
# - Chuẩn hoá wallet_id
# - Sửa lỗi hiển thị số dư âm
# - Thêm trạng thái pending cho nạp tiền
# - Sửa lỗi hiển thị số dư âm
# - Log khi nạp tiền thất bại
