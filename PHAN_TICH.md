# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3) của mã cũ

Mã cũ có cơ sở `years == 1`. Ở các tầng còn lại, phần ghép luôn cộng lãi tính từ `principal`, không phải số dư đầu năm.

| Tầng | Cách tính | Giá trị trả về |
|---|---|---:|
| years = 1 | 10.000.000 + 10.000.000 * 6 // 100 | 10.600.000 |
| years = 2 | 10.600.000 + 10.000.000 * 6 // 100 | 11.200.000 |
| years = 3 | 11.200.000 + 10.000.000 * 6 // 100 | 11.800.000 |

Lãi mỗi năm đều đang được tính trên `principal` = 10.000.000đ. Năm 1 vẫn đúng vì số dư đầu năm 1 chính là số tiền gốc. Từ năm 2, số dư đã có lãi của năm trước nên phải tính lãi trên số dư mới.

## 2. Phần ghép đúng của balance_after

Gọi kết quả năm trước là `previous_balance`. Lãi năm hiện tại phải là `previous_balance * rate // 100`, sau đó trả về `previous_balance + interest`.

```python
previous_balance = balance_after(principal, rate, years - 1)
interest = previous_balance * rate // 100
return previous_balance + interest
```

Với 10.000.000đ và 6%:
- Năm 1: lãi 600.000đ, số dư 10.600.000đ.
- Năm 2: lãi 636.000đ, số dư 11.236.000đ.
- Năm 3: lãi 674.160đ, số dư 11.910.160đ.

## 3. years = 0 và trường hợp cơ sở

Trong mã cũ, khi gọi `balance_after(10000000, 6, 0)`, điều kiện `years == 1` sai. Hàm tiếp tục gọi `balance_after(10000000, 6, -1)`, rồi -2, -3,... nên không tiến về cơ sở và cuối cùng gây `RecursionError`.

Cơ sở đúng là `if years == 0: return principal`. Đây là số dư sau 0 năm: chưa có năm nào được cộng lãi. Từ `years > 0`, mỗi lần gọi giảm years đi 1 nên tiến về 0.

## 4. Chạy tay history(10000000, 6, 2) của mã cũ

- Tầng `years = 0` trả về list `[10000000]`.
- Tầng `years = 1` gọi `.append(10600000)` trên list đó. `append()` sửa list tại chỗ nhưng giá trị trả về của nó là `None`, vì vậy tầng `years = 1` trả về `None`.
- Tầng `years = 2` nhận kết quả `None` từ lời gọi `history(..., 1)`, rồi cố gọi `.append(...)` trên `None`. Lỗi `AttributeError` xảy ra tại tầng `years = 2`.

Không được viết `return result.append(value)` vì `append()` không trả về list.

## 5. Sửa history và số lời gọi

Hàm sửa lấy lịch sử của `years - 1`, đọc số dư cuối cùng bằng `result[-1]`, tính lãi trên số dư đó, thêm số dư mới bằng `result.append(...)`, rồi `return result`.

Cách sửa này **không gọi `balance_after` ở mỗi tầng**. Mỗi tầng dùng số dư cuối của lịch sử trước đó để tính tiếp, do đó chỉ có `n + 1` lần gọi `history` khi `years = n` (gồm n tầng và một tầng cơ sở). Không cần tính lại số dư từ đầu ở từng tầng.

Nếu gọi `balance_after(principal, rate, years)` ở mỗi tầng history, số lời gọi đệ quy bên trong balance_after lần lượt là 1, 2, ..., n, tổng cộng `n(n + 1) / 2` lời gọi. Dùng phần tử cuối của lịch sử giúp tránh việc tính lặp này.

## 6. Vì sao phải làm tròn xuống từng năm?

Quy định ngân hàng yêu cầu lãi của từng năm được lấy phần nguyên ngay trong năm đó. Số dư đã làm tròn của năm trước trở thành số dư đầu năm sau. Nếu giữ phần lẻ qua nhiều năm rồi mới làm tròn một lần ở cuối, kết quả có thể khác.

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
|---:|---:|---:|---:|---:|
| 999đ | 7% | 2 | 1.142đ | 1.143đ |

Tính từng năm:
- Năm 1: lãi `999 * 7 // 100 = 69`, số dư = 1.068đ.
- Năm 2: lãi `1068 * 7 // 100 = 74`, số dư = 1.142đ.

Nếu tính một lần ở cuối bằng lãi kép chưa làm tròn từng năm: `999 * 1,07 * 1,07 = 1143,7551`, lấy phần nguyên cuối cùng là 1.143đ. Hai kết quả khác nhau nên phải làm tròn xuống từng năm đúng theo quy định.
