"""Tính số dư tiết kiệm online tự tái tục trên ví MoMo."""


def balance_after(principal, rate, years):
    # Sau 0 năm, số dư vẫn bằng số tiền gửi ban đầu.
    if years == 0:
        return principal

    # Tính số dư của năm trước, sau đó cộng lãi trên số dư đó.
    previous_balance = balance_after(principal, rate, years - 1)
    interest = previous_balance * rate // 100
    return previous_balance + interest


def history(principal, rate, years):
    # Lịch sử năm 0 chỉ có số tiền gửi ban đầu.
    if years == 0:
        return [principal]

    # Lấy lịch sử đến năm trước rồi tính tiếp từ số dư cuối cùng.
    result = history(principal, rate, years - 1)
    previous_balance = result[-1]
    interest = previous_balance * rate // 100
    result.append(previous_balance + interest)
    return result


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
