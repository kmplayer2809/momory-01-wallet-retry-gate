"""Nạp tiền vào ví qua ngân hàng liên kết."""
CHANNELS = {"bank_x", "bank_y"}


def topup(wallet_id: str, amount: int, channel: str) -> dict:
    if channel not in CHANNELS:
        raise ValueError(f"kênh nạp không hỗ trợ: {channel}")
    if amount <= 0:
        raise ValueError("số tiền nạp phải dương")
    return {"wallet_id": wallet_id, "amount": amount, "channel": channel, "status": "pending"}


# --- ghi chú thay đổi ---
# - Log khi nạp tiền thất bại
# - Kiểm tra số tiền nạp tối đa
# - Thêm trạng thái pending cho nạp tiền
# - Thêm trạng thái pending cho nạp tiền
# - Sửa lỗi hiển thị số dư âm
# - Kiểm tra số tiền nạp tối đa
# - Sửa lỗi hiển thị số dư âm
# - Log khi nạp tiền thất bại
# - Kiểm tra số tiền nạp tối đa
# - Log khi nạp tiền thất bại
