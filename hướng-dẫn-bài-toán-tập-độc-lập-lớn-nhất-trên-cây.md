# Tập độc lập lớn nhất trên cây (Maximum Independent Set on a Tree)

Dự án/Tài liệu này trình bày lý thuyết, công thức truy hồi và mã nguồn minh họa cho bài toán **Tập độc lập lớn nhất trên cây** sử dụng kỹ thuật **Quy hoạch động trên cây (Tree DP)**.

---

## 1. Giới thiệu bài toán

### Khái niệm cơ bản

* **Đỉnh (Node/Vertex):** Các phần tử trong cấu trúc dữ liệu.
* **Cạnh (Edge):** Đoạn thẳng nối hai đỉnh kề nhau, thể hiện mối quan hệ trực tiếp.
* **Cây (Tree):** Đồ thị vô hướng, liên thông, không có chu trình. Một cây gồm $N$ đỉnh sẽ có đúng $N - 1$ cạnh.

### Phát biểu bài toán

Cho một cây gồm $N$ đỉnh và $N - 1$ cạnh. Một **tập độc lập (Independent Set)** là tập hợp các đỉnh sao cho **không có hai đỉnh nào trong tập được nối trực tiếp với nhau bởi một cạnh**.

**Yêu cầu:** Tìm số lượng đỉnh lớn nhất của một tập độc lập trên cây đã cho.

---

## 2. Ý tưởng giải bằng Quy hoạch động (Tree DP)

Trên đồ thị tổng quát, bài toán tìm tập độc lập lớn nhất là bài toán NP-hard với độ phức tạp vét cạn lên tới $O(2^N)$. Tuy nhiên, nhờ tính chất **không có chu trình** và có thể phân chia thành các **cây con độc lập**, ta có thể giải quyết bài toán trên cây trong thời gian tuyến tính $O(N)$ bằng cách:

1. **Chọn gốc:** Chọn một đỉnh bất kỳ (thường là đỉnh `1`) làm gốc để định hướng cây.
2. **Duyệt DFS (Post-order):** Đi xuống các nút lá trước, tính toán kết quả cho các cây con rồi tổng hợp ngược lên đỉnh cha.
3. **Tổng hợp trạng thái:** Kết quả tại đỉnh cha phụ thuộc trực tiếp vào trạng thái lựa chọn (có chọn hoặc không chọn) của các đỉnh con.

---

## 3. Xây dựng công thức truy hồi

Tại mỗi đỉnh $u$, ta định nghĩa hai trạng thái quy hoạch động cho cây con gốc $u$:

* $dp[u][0]$: Kích thước tập độc lập lớn nhất trong cây con gốc $u$ khi **KHÔNG chọn** đỉnh $u$.
* $dp[u][1]$: Kích thước tập độc lập lớn nhất trong cây con gốc $u$ khi **CÓ chọn** đỉnh $u$.

### Trường hợp cơ sở (tại nút lá)

Với mọi đỉnh lá $u$ (không có con):

$$
dp[u][0] = 0, \quad dp[u][1] = 1
$$

### Công thức chuyển trạng thái

Với mỗi đỉnh $u$ và tập các đỉnh con trực tiếp $v$ của $u$:

1. **Nếu KHÔNG chọn $u$:** Các đỉnh con $v$ có thể tự do chọn hoặc không chọn, ta chọn phương án lớn hơn của mỗi con:

   $$
   dp[u][0] = \sum_{v \in \text{con}(u)} \max(dp[v][0], dp[v][1])
   $$

2. **Nếu CÓ chọn $u$:** Tất cả các đỉnh con $v$ bắt buộc **không được chọn** để tránh kề nhau:

   $$
   dp[u][1] = 1 + \sum_{v \in \text{con}(u)} dp[v][0]
   $$

### Đáp án toàn cây

Sau khi duyệt DFS xong từ gốc `root`:

$$
\text{Kết quả} = \max(dp[\text{root}][0], dp[\text{root}][1])
$$

---

## 4. Ví dụ minh họa (Cây 7 đỉnh)

Xét cây gồm 7 đỉnh với gốc là `1`, các cạnh: `(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)`.

| Đỉnh $u$ | $dp[u][0]$ (Không chọn $u$) | $dp[u][1]$ (Có chọn $u$) | Giải thích |
| :--- | :---: | :---: | :--- |
| **4, 5, 6, 7** (lá) | `0` | `1` | Trường hợp cơ sở |
| **2** | `max(0,1) + max(0,1) = 2` | `1 + 0 + 0 = 1` | Con là `4, 5` |
| **3** | `max(0,1) + max(0,1) = 2` | `1 + 0 + 0 = 1` | Con là `6, 7` |
| **1** (gốc) | `max(2,1) + max(2,1) = 4` | `1 + 2 + 2 = 5` | Con là `2, 3` |

* **Kích thước lớn nhất:** $\max(4, 5) = 5$
* **Tập đỉnh tối ưu:** `{1, 4, 5, 6, 7}`

---

## 5. Mã nguồn minh họa (Python)

```python
from collections import defaultdict

def max_independent_set_tree(n: int, edges: list[tuple[int, int]], root: int = 1):
    tree = defaultdict(list)
    for u, v in edges:
        tree[u].append(v)
        tree[v].append(u)

    dp = [[0, 0] for _ in range(n + 1)]
    parent = [0] * (n + 1)

    def dfs(u: int, p: int):
        parent[u] = p
        dp[u][0] = 0
        dp[u][1] = 1
        for v in tree[u]:
            if v == p:
                continue
            dfs(v, u)
            dp[u][0] += max(dp[v][0], dp[v][1])
            dp[u][1] += dp[v][0]

    # Truy vết các đỉnh được chọn
    chosen = []
    def collect(u: int, take_u: bool):
        if take_u:
            chosen.append(u)
            for v in tree[u]:
                if v != parent[u]:
                    collect(v, False)
        else:
            for v in tree[u]:
                if v != parent[u]:
                    collect(v, dp[v][1] > dp[v][0])

    dfs(root, 0)
    collect(root, dp[root][1] > dp[root][0])

    return max(dp[root][0], dp[root][1]), sorted(chosen)

if __name__ == "__main__":
    n = 7
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
    ans, chosen = max_independent_set_tree(n, edges, root=1)
    print(f"Kích thước tập độc lập lớn nhất: {ans}")
    print(f"Các đỉnh được chọn: {chosen}")
```

---

## 6. Cách chạy demo

1. Đảm bảo máy tính đã cài đặt **Python 3.x**.
2. Lưu đoạn mã trên thành tệp `mis_tree.py`.
3. Mở Terminal / Command Prompt tại thư mục chứa tệp và chạy:

   ```bash
   python mis_tree.py
   ```
4. Kết quả hiển thị:

   ```text
   Kích thước tập độc lập lớn nhất: 5
   Các đỉnh được chọn: [1, 4, 5, 6, 7]
   ```

---

## 7. Đánh giá độ phức tạp

* **Độ phức tạp thời gian:** $O(N)$ — Mỗi đỉnh và mỗi cạnh được thăm đúng một lần trong quá trình duyệt DFS.
* **Độ phức tạp không gian:** $O(N)$ — Sử dụng danh sách kề, mảng `dp[N][2]` và ngăn xếp đệ quy DFS.