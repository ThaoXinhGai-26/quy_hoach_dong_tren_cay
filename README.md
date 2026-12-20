# Tập độc lập lớn nhất trên cây

Demo quy hoạch động trên cây (Tree DP) để tìm **kích thước tập độc lập lớn
nhất** và truy vết một tập đỉnh đạt kích thước đó. Hai đỉnh được chọn không
được nối với nhau bởi một cạnh.

## Cấu trúc

- `src/solve.py`: thuật toán và chương trình dòng lệnh.
- `tests/test_solve.py`: kiểm thử tự động bằng `unittest`.
- `hướng-dẫn-bài-toán-tập-độc-lập-lớn-nhất-trên-cây.md`: phần giải thích lý
  thuyết.

## Ý tưởng

Chọn một đỉnh làm gốc. Với mỗi đỉnh `u`, tính hai trạng thái cho cây con gốc
`u`:

- `dp0[u]`: đáp án tốt nhất khi không chọn `u`.
- `dp1[u]`: đáp án tốt nhất khi chọn `u`.

Với các con trực tiếp `v` của `u`:

```text
dp0[u] = sum(max(dp0[v], dp1[v]))
dp1[u] = 1 + sum(dp0[v])
```

Đáp án là `max(dp0[root], dp1[root])`. Sau đó lần ngược trạng thái để lấy một
tập đỉnh tối ưu. Chương trình duyệt cây lặp, không dùng đệ quy nên vẫn chạy
được với cây dạng đường đi có độ sâu lớn. Nếu hai trạng thái bằng nhau, chương
trình ưu tiên không chọn đỉnh hiện tại để kết quả truy vết ổn định.

## Chạy chương trình

Cần Python 3.9 trở lên. Định dạng đầu vào: số nguyên `n`, tiếp theo là `n - 1`
cặp `u v`, mỗi cặp mô tả một cạnh; các đỉnh được đánh số từ `1` đến `n`.

Ví dụ:

```text
7
1 2
1 3
2 4
2 5
3 6
3 7
```

Chạy từ thư mục gốc repo:

```bash
python3 src/solve.py < input.txt
```

Dòng đầu ra là kích thước lớn nhất, dòng thứ hai là danh sách đỉnh của một
tập tối ưu:

```text
5
1 4 5 6 7
```

Đầu vào không hợp lệ (không phải cây, sai số lượng cạnh, hoặc đỉnh ngoài
khoảng `1..n`) được báo ra `stderr` và chương trình trả mã thoát khác `0`.

## Chạy kiểm thử

```bash
python3 -m unittest discover -s tests -v
```

Các kiểm thử bao gồm cây một đỉnh, đường đi, hình sao, ví dụ 7 đỉnh, đường đi
dài để kiểm tra không phụ thuộc giới hạn đệ quy, và các đầu vào không hợp lệ.

## Độ phức tạp

- Thời gian: `O(n)`.
- Bộ nhớ: `O(n)`.
