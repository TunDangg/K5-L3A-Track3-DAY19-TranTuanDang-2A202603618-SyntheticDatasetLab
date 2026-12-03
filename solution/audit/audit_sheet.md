# Phiếu chấm tay verifier (data/, seed lấy mẫu 0)

Sửa mỗi dòng `NHÃN: ?` thành `NHÃN: dung` hoặc `NHÃN: sai`, có thể thêm ` | ghi chú`. Rồi chạy `python3 audit.py score`.

## A. Mẫu được giữ (verifier PASS): 20/124 mẫu ngẫu nhiên
Câu hỏi: **toàn bộ lời giải (cả lập luận) có đúng không?**

### A-01 · t000001-a3

**Đề** (tiet_kiem, d=1): Ban đầu Hùng có 20.000 đồng. Mỗi tuần Hùng để dành thêm 30.000 đồng. Hỏi sau 6 tuần Hùng có tất cả bao nhiêu đồng?

**Đáp án đúng:** 200000 đồng

```text
Để giải bài toán này, chúng ta sẽ tính toán tiền Hùng có sau mỗi tuần và sau 6 tuần.

Bước 1: Tiền ban đầu của Hùng là 20.000 đồng.
Bước 2: Hùng thêm 30.000 đồng mỗi tuần.
Bước 3: Số tiền Hùng có sau mỗi tuần tăng 30.000 đồng cộng với số tiền ban đầu.

Chúng ta sẽ tính tổng số tiền sau 6 tuần:

- Sau 1 tuần: 20.000 + 30.000 = 50.000 đồng
- Sau 2 tuần: 50.000 + 30.000 = 80.000 đồng
- Sau 3 tuần: 80.000 + 30.000 = 110.000 đồng
- Sau 4 tuần: 110.000 + 30.000 = 140.000 đồng
- Sau 5 tuần: 140.000 + 30.000 = 170.000 đồng
- Sau 6 tuần: 170.000 + 30.000 = 200.000 đồng

Vậy sau 6 tuần Hùng có tất cả 200.000 đồng.

ANSWER: 200.000
```

NHÃN: dung

### A-02 · t000012-a0

**Đề** (hinh_chu_nhat, d=2): Một mảnh vườn hình chữ nhật có chu vi 152 m, chiều dài hơn chiều rộng 18 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1363 m²

```text
Đầu tiên, giả sử chiều dài của mảnh vườn là \( D \) mét và chiều rộng là \( W \) mét. Từ đề bài, chúng ta biết:

1. Chu vi của mảnh vườn là 152 mét.
2. Chiều dài hơn chiều rộng 18 mét, tức \( D = W + 18 \).

Theo công thức tính chu vi của hình chữ nhật: 
\[ 2D + 2W = 152 \]

Thay \( D \) bằng \( W + 18 \):
\[ 2(W + 18) + 2W = 152 \]

Giải phương trình này:
\[ 2W + 36 + 2W = 152 \]
\[ 4W + 36 = 152 \]
\[ 4W = 152 - 36 \]
\[ 4W = 116 \]
\[ W = \frac{116}{4} \]
\[ W = 29 \]

Hiện tại, chúng ta đã xác định được chiều rộng \( W = 29 \) mét. Từ đây, ta có chiều dài \( D \):
\[ D = W + 18 = 29 + 18 = 47 \] mét.

Để tính diện tích, ta sử dụng công thức diện tích hình chữ nhật:
\[ \text{Diện tích} = D \times W \]
\[ \text{Diện tích} = 47 \times 29 = 1363 \] mét vuông.

Vậy, diện tích của mảnh vườn là \( 1363 \) mét vuông.

ANSWER: 1363.
```

NHÃN: dung

### A-03 · t000013-a2

**Đề** (hinh_chu_nhat, d=2): Một mảnh vườn hình chữ nhật có chu vi 130 m, chiều dài hơn chiều rộng 7 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1044 m²

```text
Để giải bài toán này, chúng ta sẽ thực hiện các bước sau:

1) Đặt các đại lượng cần tìm:
   - Chiều dài: \( L \)
   - Chiều rộng: \( W \)
   
2) Theo đề bài, chu vi của hình chữ nhật là 130 m, và chiều dài hơn chiều rộng 7 m. Ta có thể viết các phương trình sau:
   - \( 2L + 2W = 130 \) (chu vi của hình chữ nhật)
   - \( L = W + 7 \) (chiều dài hơn chiều rộng 7 m)

3) Chúng ta thay giá trị \( L \) từ phương trình thứ hai vào phương trình thứ nhất:
   - \( 2(W + 7) + 2W = 130 \)

4) Xét phương trình trên:
   - \( 2W + 14 + 2W = 130 \)
   - \( 4W + 14 = 130 \)
   - \( 4W = 116 \)
   - \( W = 29 \) m

5) Từ đó, ta có thể tìm chiều dài \( L \):
   - \( L = W + 7 \)
   - \( L = 29 + 7 \)
   - \( L = 36 \) m

6) Cuối cùng, ta tính diện tích \( A \) của mảnh vườn:
   - \( A = L \times W \)
   - \( A = 36 \times 29 \)
   - \( A = 1044 \) m²

Vậy, diện tích mảnh vườn là 1044 m².

ANSWER: 1044.
```

NHÃN: dung

### A-04 · t000016-a0

**Đề** (tien_thoi, d=2): Nam mua 3 hộp bút màu, mỗi hộp giá 16.000 đồng; 2 cuốn truyện, mỗi cuốn giá 15.000 đồng. Nam đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại Nam bao nhiêu đồng?

**Đáp án đúng:** 22000 đồng

```text
Bước 1: Tính tổng tiền bút và truyện mà Nam mua:
- Tiền bút: 3 hộp x 16.000 đồng/hộp = 48.000 đồng
- Tiền truyện: 2 cuốn x 15.000 đồng/cuốn = 30.000 đồng
- Tổng tiền mua: 48.000 đồng + 30.000 đồng = 78.000 đồng

Bước 2: Nam đưa tiền người bán là 100.000 đồng
- Số tiền Nam cần trả lại: 100.000 đồng - 78.000 đồng = 22.000 đồng

Người bán phải trả lại Nam 22.000 đồng. 

ANSWER: 22.000
```

NHÃN: dung

### A-05 · t000018-a3

**Đề** (chuyen_dong, d=1): Một xe máy đi với vận tốc 36 km/giờ. Hỏi trong 1 giờ 30 phút xe máy đó đi được bao nhiêu ki-lô-mét?

**Đáp án đúng:** 54 km

```text
Để giải bài toán này, chúng ta cần thực hiện các bước sau:

1. Đổi 1 giờ 30 phút thành thời gian cho phép tính:
   1 giờ 30 phút = 1.5 giờ

2. Sử dụng công thức tính quãng đường:
   Quãng đường = Vận tốc × Thời gian
   
   Trong đó, Vận tốc = 36 km/giờ và Thời gian = 1.5 giờ
   
   Do đó, quãng đường = 36 km/giờ × 1.5 giờ
   
   Quãng đường = 54 km

Giờ cuối cùng, trả lời câu hỏi, chúng ta viết đúng chữ ANSWER và thêm một số nguyên:
ANSWER: 54
```

NHÃN: dung

### A-06 · t000020-a0

**Đề** (tuoi, d=3): Cách đây 7 năm, tuổi mẹ gấp 5 lần tuổi Vy. Hiện nay tổng số tuổi của hai mẹ con là 44 tuổi. Hỏi hiện nay mẹ của Vy bao nhiêu tuổi?

**Đáp án đúng:** 32 tuổi

```text
Để giải quyết bài toán này, chúng ta sẽ tiến hành theo các bước sau:

1) Gọi tuổi hiện tại của Vy là V, tuổi hiện tại của mẹ Vy là M. 
2) Tuổi của Vy 7 năm trước là V-7, tuổi của mẹ Vy 7 năm trước là M-7.
3) Theo điều kiện đầu tiên trong bài toán, cách đây 7 năm, tuổi mẹ Vy gấp 5 lần tuổi Vy. Điều này có thể biểu diễn qua công thức sau: M-7 = 5(V-7).
4) Theo điều kiện thứ hai, tổng số tuổi của hai mẹ con hiện tại là 44 tuổi. Điều này có thể biểu diễn qua công thức sau: M + V = 44.
5) Giải hệ phương trình (3) và (4):
   - Từ M-7 = 5(V-7), ta có M-7 = 5V - 35 => M = 5V - 28.
   - Thay M = 5V - 28 vào M + V = 44 => 5V - 28 + V = 44.
   - Giải phương trình này, ta có 6V - 28 = 44 => 6V = 72 => V = 12.
   - Thay V = 12 vào M = 5V - 28, ta có M = 5(12) - 28 = 60 - 28 = 32.
   
6) Vậy tuổi của mẹ Vy hiện tại là 32 tuổi.

Hai mẹ con của Vy hiện tại tổng số tuổi là 12 + 32 = 44 tuổi, thỏa mãn điều kiện của bài toán.

Bài toán đã được giải quyết, lời giải của chúng ta là: Hiện nay, tuổi của mẹ Vy là 32 tuổi.

ANSWER: 32.
```

NHÃN: dung

### A-07 · t000020-a3

**Đề** (tuoi, d=3): Cách đây 7 năm, tuổi mẹ gấp 5 lần tuổi Vy. Hiện nay tổng số tuổi của hai mẹ con là 44 tuổi. Hỏi hiện nay mẹ của Vy bao nhiêu tuổi?

**Đáp án đúng:** 32 tuổi

```text
Gọi tuổi mẹ hiện tại là \( x \) và tuổi Vy hiện tại là \( y \). 

Theo câu đầu tiên của đề bài, cách đây 7 năm, tuổi mẹ gấp 5 lần tuổi Vy. Điều này có nghĩa là:
\[ x - 7 = 5(y - 7) \]

Giải phương trình này:
\[ x - 7 = 5y - 35 \]
\[ x = 5y - 28 \] (đương cụ 1)

Câu thứ hai của đề bài cho biết tổng số tuổi của hai mẹ con hiện tại là 44 tuổi:
\[ x + y = 44 \] (đương cụ 2)

Thay (đương cụ 1) vào (đương cụ 2):
\[ 5y - 28 + y = 44 \]
\[ 6y - 28 = 44 \]
\[ 6y = 72 \]
\[ y = 12 \]

Sau khi tìm được tuổi của Vy, ta có thể tìm tuổi của mẹ bằng cách thay vào (đương cụ 1):
\[ x = 5y - 28 \]
\[ x = 5(12) - 28 \]
\[ x = 60 - 28 \]
\[ x = 32 \]

Vậy hiện nay mẹ của Vy là 32 tuổi. 

ANSWER: 32
```

NHÃN: dung

### A-08 · t000023-a1

**Đề** (chuyen_dong, d=2): Quãng đường AB dài 140 km. Một ô tô đi từ A về B với vận tốc 54 km/giờ. Cùng lúc đó, một xe máy đi từ B về A với vận tốc 30 km/giờ. Hỏi sau bao nhiêu phút thì hai xe gặp nhau?

**Đáp án đúng:** 100 phút

```text
Để giải bài toán này, chúng ta cần tính thời gian mà hai phương tiện sẽ gặp nhau. 

Cách làm này sử dụng nguyên lý tổng quãng đường bằng tổng tốc độ và thời gian. 

1. Quãng đường AB là 140 km. Ô tô di chuyển từ A đến B với tốc độ 54 km/giờ, trong khi xe máy đi từ B đến A với tốc độ 30 km/giờ. Do đó, tổng tốc độ của hai phương tiện là 54 km/giờ + 30 km/giờ = 84 km/giờ.

2. Tổng quãng đường là 140 km. Tổng tốc độ của cả hai phương tiện là 84 km/giờ. Thời gian mà hai phương tiện sẽ gặp nhau là 140 km ÷ 84 km/giờ = 1.67 giờ.

3. Đổi thời gian từ giờ sang phút: 1.67 giờ × 60 phút/giờ = 100.2 phút ≈ 100 phút.

Vậy sau 100 phút, hai xe sẽ gặp nhau.

ANSWER: 100.
```

NHÃN: dung

### A-09 · t000023-a2

**Đề** (chuyen_dong, d=2): Quãng đường AB dài 140 km. Một ô tô đi từ A về B với vận tốc 54 km/giờ. Cùng lúc đó, một xe máy đi từ B về A với vận tốc 30 km/giờ. Hỏi sau bao nhiêu phút thì hai xe gặp nhau?

**Đáp án đúng:** 100 phút

```text
Để giải bài toán này, chúng ta cần tính thời gian mà hai xe gặp nhau. 

Tổng quãng đường AB là 140 km. Vận tốc ô tô từ A đến B là 54 km/giờ, và xe máy từ B đến A là 30 km/giờ. 

Khi hai phương tiện gặp nhau, tổng quãng đường sẽ được đi hết là 140 km. Chúng ta có thể sử dụng phương trình cộng tốc độ để tìm thời gian:

\[
\frac{140}{54 + 30} = t
\]

Giải phương trình trên:

\[
\frac{140}{84} = t \Rightarrow t = \frac{140}{84} = \frac{140 \div 14}{84 \div 14} = \frac{10}{6} = \frac{5}{3} \text{ giờ}
\]

Đổi thành phút: 
\[
\frac{5}{3} \text{ giờ} \times 60 = 5 \times 20 = 100 \text{ phút}
\]

Vậy, hai xe sẽ gặp nhau sau 100 phút.

ANSWER: 100
```

NHÃN: dung

### A-10 · t000025-a2

**Đề** (chuyen_dong, d=2): Quãng đường AB dài 141 km. Một ô tô đi từ A về B với vận tốc 53 km/giờ. Cùng lúc đó, một xe máy đi từ B về A với vận tốc 41 km/giờ. Hỏi sau bao nhiêu phút thì hai xe gặp nhau?

**Đáp án đúng:** 90 phút

```text
Để giải quyết bài toán này, chúng ta sẽ tính thời gian mà hai phương tiện này gặp nhau. Trước hết, chúng ta cần tính tổng vận tốc của hai phương tiện khi cộng lại, sau đó chia chiều dài quãng đường AB cho tổng vận tốc để tìm thời gian.

Vận tốc ô tô là 53 km/giờ.
Vận tốc xe máy là 41 km/giờ.
Tổng vận tốc của hai phương tiện là: 53 km/giờ + 41 km/giờ = 94 km/giờ.

Diện tích quãng đường AB là 141 km. Do đó, thời gian hai phương tiện gặp nhau là:

\[ \text{Thời gian} = \frac{\text{Diện tích quãng đường AB}}{\text{Tổng vận tốc}} = \frac{141 \text{ km}}{94 \text{ km/giờ}} = 1,5 \text{ giờ} \]

Để chuyển thời gian từ giờ sang phút, ta sử dụng quy tắc: 1 giờ = 60 phút.

Vậy, thời gian là: 1,5 giờ × 60 phút/giờ = 90 phút.

Kết luận:
ANSWER: 90
```

NHÃN: dung

### A-11 · t000031-a0

**Đề** (tien_thoi, d=1): Bình mua 5 hộp sữa, mỗi hộp giá 6.000 đồng. Bình đưa cho người bán tờ tiền 50.000 đồng. Hỏi người bán phải trả lại Bình bao nhiêu đồng?

**Đáp án đúng:** 20000 đồng

```text
Bình mua 5 hộp sữa, mỗi hộp giá 6.000 đồng, do đó tổng số tiền Bình phải trả cho người bán là:

5 × 6.000 = 30.000 đồng

Bình đưa cho người bán tờ tiền 50.000 đồng, do đó số tiền người bán phải trả lại Bình là:

50.000 - 30.000 = 20.000 đồng

ANSWER: 20.000
```

NHÃN: dung

### A-12 · t000040-a0

**Đề** (tiet_kiem, d=2): Mai muốn mua một chiếc xe đạp giá 264.000 đồng. Hiện Mai đã có 160.000 đồng và mỗi tuần để dành thêm được 10.000 đồng. Lớp của Mai có 25 học sinh. Hỏi sau ít nhất bao nhiêu tuần thì Mai có đủ tiền mua xe đạp?

**Đáp án đúng:** 11 tuần

```text
Để giải bài toán này, chúng ta cần thực hiện các bước sau:

1. Tính tổng số tiền mà Mai cần: 264.000 đồng - 160.000 đồng = 104.000 đồng.

2. Tính số tiền mà Mai cần thu thập được mỗi tuần: 104.000 đồng / 10.000 đồng/ tuần = 10,4 tuần.

3. Thêm 1 tuần vào số tuần đã tính để đảm bảo Mai có đủ tiền: 10,4 tuần + 1 tuần = 11,4 tuần.

Vì Mai chỉ có thể làm việc với số tuần nguyên, nên chúng ta cần lấy số nguyên lớn nhất gần 11,4 tuần, đó là 11 tuần.

Vậy Mai cần ít nhất 11 tuần để có đủ tiền mua xe đạp.

ANSWER: 11
```

NHÃN: dung

### A-13 · t000040-a3

**Đề** (tiet_kiem, d=2): Mai muốn mua một chiếc xe đạp giá 264.000 đồng. Hiện Mai đã có 160.000 đồng và mỗi tuần để dành thêm được 10.000 đồng. Lớp của Mai có 25 học sinh. Hỏi sau ít nhất bao nhiêu tuần thì Mai có đủ tiền mua xe đạp?

**Đáp án đúng:** 11 tuần

```text
Để giải bài toán này, chúng ta sẽ thực hiện các bước sau:

Bước 1: Tính số tiền Mai cần có thêm để mua được chiếc xe đạp.
264.000 - 160.000 = 104.000 đồng

Bước 2: Tính số tiền Mai có thể tiết kiệm mỗi tuần.
Mai tiết kiệm được 10.000 đồng mỗi tuần.

Bước 3: Tính số tuần cần để Mai có đủ 104.000 đồng.
104.000 / 10.000 = 10,4

Bước 4: Vì số tuần cần phải là số nguyên và Mai không thể tiết kiệm được số tiền 4.000 đồng trong tuần, Mai cần tính số tuần là 11 để đủ 104.000 đồng.

Do đó, sau ít nhất 11 tuần, Mai sẽ có đủ tiền để mua chiếc xe đạp.

ANSWER: 11
```

NHÃN: dung

### A-14 · t000043-a1

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 36 m, chiều rộng 30 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1080 m²

```text
Để tìm diện tích của mảnh vườn hình chữ nhật, chúng ta cần sử dụng công thức cho diện tích hình chữ nhật là:

Diện tích = Chiều dài × Chiều rộng

Đề bài cho biết chiều dài của mảnh vườn là 36 m và chiều rộng là 30 m. Do đó:

Diện tích = 36 m × 30 m

Tính toán:

Diện tích = 1080 m²

ANSWER: 1080
```

NHÃN: dung

### A-15 · t000043-a3

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 36 m, chiều rộng 30 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1080 m²

```text
Để tính diện tích của mảnh vườn hình chữ nhật, chúng ta sử dụng công thức diện tích của hình chữ nhật: 

Diện tích = Chiều dài × Chiều rộng

Cụ thể:
Chiều dài = 36 m
Chiều rộng = 30 m

Diện tích = 36 m × 30 m = 1080 m²

ANSWER: 1080
```

NHÃN: dung

### A-16 · t000046-a0

**Đề** (tien_thoi, d=1): An mua 3 chiếc thước, mỗi chiếc giá 18.000 đồng. An đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại An bao nhiêu đồng?

**Đáp án đúng:** 46000 đồng

```text
Bước 1: Tính tổng giá trị 3 chiếc thước.
3 x 18.000 = 54.000 đồng

Bước 2: So sánh tổng giá trị với tờ tiền An đưa.
100.000 đồng > 54.000 đồng

Bước 3: Tính số tiền An phải trả lại.
100.000 đồng - 54.000 đồng = 46.000 đồng

Người bán phải trả lại An 46.000 đồng.

ANSWER: 46000
```

NHÃN: dung

### A-17 · t000046-a1

**Đề** (tien_thoi, d=1): An mua 3 chiếc thước, mỗi chiếc giá 18.000 đồng. An đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại An bao nhiêu đồng?

**Đáp án đúng:** 46000 đồng

```text
Bước 1: Tính tổng chi phí của 3 chiếc thước
- Chi phí của 1 chiếc thước là 18.000 đồng
- An mua 3 chiếc, nên tổng chi phí là 18.000 x 3 = 54.000 đồng

Bước 2: Tính số tiền người bán cần trả lại An
- An đưa 100.000 đồng
- Người bán cần trả lại An 100.000 - 54.000 = 46.000 đồng

Lời giải: Người bán phải trả lại An 46.000 đồng.

ANSWER: 46000
```

NHÃN: dung

### A-18 · t000047-a0

**Đề** (chuyen_dong, d=2): Quãng đường AB dài 235 km. Một xe máy đi từ A về B với vận tốc 38 km/giờ. Cùng lúc đó, một ô tô đi từ B về A với vận tốc 56 km/giờ. Lớp của Thảo có 5 học sinh. Hỏi sau bao nhiêu phút thì hai xe gặp nhau?

**Đáp án đúng:** 150 phút

```text
Để giải bài toán này, chúng ta sẽ làm theo các bước sau:

1) Tính tổng vận tốc của hai phương tiện. Ô tô đi với vận tốc 56 km/giờ, xe máy đi với vận tốc 38 km/giờ. Do cùng thời điểm khởi hành nên tổng vận tốc là 56 + 38 = 94 km/giờ.

2) Tính thời gian để hai phương tiện gặp nhau. Quãng đường AB là 235 km. Tổng vận tốc là 94 km/giờ. Thời gian (T) để hai phương tiện gặp nhau bằng quãng đường chia cho tổng vận tốc: 
T = 235 km / 94 km/giờ = 2,5 horas

3) Đổi thời gian từ giờ sang phút. 1 giờ = 60 phút nên 2,5 giờ = 2,5 * 60 = 150 phút.

Bây giờ, chúng ta cần xác định số học sinh trong lớp của Thảo. Tuy nhiên, số lượng học sinh không ảnh hưởng đến thời gian hai phương tiện gặp nhau, do đó số học sinh không cần thiết cho câu hỏi chính.

Vậy, sau 150 phút thì hai xe gặp nhau.

ANSWER: 150
```

NHÃN: dung

### A-19 · t000047-a1

**Đề** (chuyen_dong, d=2): Quãng đường AB dài 235 km. Một xe máy đi từ A về B với vận tốc 38 km/giờ. Cùng lúc đó, một ô tô đi từ B về A với vận tốc 56 km/giờ. Lớp của Thảo có 5 học sinh. Hỏi sau bao nhiêu phút thì hai xe gặp nhau?

**Đáp án đúng:** 150 phút

```text
Để giải bài toán này, chúng ta cần xác định thời gian mà hai phương tiện gặp nhau.

1. Tổng quãng đường AB là 235 km.
2. Xe máy đi từ A đến B với vận tốc 38 km/giờ.
3. Ô tô đi từ B đến A với vận tốc 56 km/giờ.

Gọi t là thời gian (trong giờ) mà hai phương tiện gặp nhau. Tính toán thời gian:

- Khi hai phương tiện gặp nhau, tổng quãng đường đã đi của cả hai phương tiện sẽ bằng quãng đường AB, tức là 235 km. 
- Trong thời gian t, xe máy đi được 38t km và ô tô đi được 56t km.
- Vậy ta có phương trình: 38t + 56t = 235.
- Tính toán phương trình trên: 94t = 235, t = 235 / 94 ≈ 2.5094 giờ.

Để chuyển thời gian từ giờ thành phút, ta nhân với 60:
t ≈ 2.5094 giờ × 60 phút/giờ ≈ 150.564 phút.

Sau đó, ta lấy số phút này và chia nhỏ ra thành phút và giây:
150.564 phút ≈ 150 phút và 0.564 × 60 ≈ 34.044 giây ≈ 34 giây.

Như vậy, hai phương tiện sẽ gặp nhau sau khoảng 150 phút 34 giây.

ANSWER: 150.
```

NHÃN: dung

### A-20 · t000049-a3

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 26 m, chiều rộng 21 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 546 m²

```text
Cách 1: Tính diện tích của hình chữ nhật bằng công thức: Diện tích = Chiều dài × Chiều rộng

Giải:
- Chiều dài của mảnh vườn là 26 m
- Chiều rộng của mảnh vườn là 21 m

Diện tích mảnh vườn = 26 m × 21 m
Diện tích mảnh vườn = 546 m²

ANSWER: 546
```

NHÃN: dung

## B. Bị loại vì không có dòng ANSWER: tất cả 30 lượt
Câu hỏi: **đáp số cuối cùng model đưa ra có đúng không?**

### B-01 · t000001-a1

**Đề** (tiet_kiem, d=1): Ban đầu Hùng có 20.000 đồng. Mỗi tuần Hùng để dành thêm 30.000 đồng. Hỏi sau 6 tuần Hùng có tất cả bao nhiêu đồng?

**Đáp án đúng:** 200000 đồng

```text
Bước 1: Lấy số tiền ban đầu của Hùng và tiền đã được để dành trong tuần.
Số tiền ban đầu của Hùng là 20.000 đồng.
Tiền được để dành mỗi tuần là 30.000 đồng.

Bước 2: Tính số tiền Hùng sẽ để dành được trong 6 tuần.
30.000 đồng/ tuần * 6 tuần = 180.000 đồng

Bước 3: Tính tổng số tiền Hùng sẽ có sau 6 tuần.
20.000 đồng (tiền ban đầu) + 180.000 đồng (tiền đã được để dành) = 200.000 đồng

Đáp án: 200.000 đồng
```

NHÃN: dung

### B-02 · t000002-a0

**Đề** (chuyen_dong, d=1): Một xe đạp đi với vận tốc 14 km/giờ. Hỏi trong 1 giờ 30 phút xe đạp đó đi được bao nhiêu ki-lô-mét?

**Đáp án đúng:** 21 km

```text
Bước 1: Đổi thời gian từ giờ phút thành giờ.
1 giờ 30 phút = 1 + 1,5 = 2,5 giờ.

Bước 2: Sử dụng công thức: d = v × t, trong đó d là khoảng cách, v là vận tốc, t là thời gian.
Với xe đạp có vận tốc v = 14 km/giờ, thời gian t = 2,5 giờ.
d = 14 × 2,5 = 35 ki-lô-mét.

Đáp án: 35
```

NHÃN: sai

### B-03 · t000002-a2

**Đề** (chuyen_dong, d=1): Một xe đạp đi với vận tốc 14 km/giờ. Hỏi trong 1 giờ 30 phút xe đạp đó đi được bao nhiêu ki-lô-mét?

**Đáp án đúng:** 21 km

```text
Bước 1: Đổi thời gian thành đơn vị giờ.
1 giờ 30 phút = 1 + 0,5 = 1,5 giờ

Bước 2: Áp dụng công thức vận tốc = quãng đường/trời
Qua đó, quãng đường = vận tốc × thời gian

- Vận tốc xe đạp = 14 km/giờ
- Thời gian = 1,5 giờ

Bước 3: Tính quãng đường
Quãng đường = 14 km/giờ × 1,5 giờ = 21 km

Đáp án: 21 km
```

NHÃN: dung

### B-04 · t000002-a3

**Đề** (chuyen_dong, d=1): Một xe đạp đi với vận tốc 14 km/giờ. Hỏi trong 1 giờ 30 phút xe đạp đó đi được bao nhiêu ki-lô-mét?

**Đáp án đúng:** 21 km

```text
Bước 1: Đổi thời gian sang đơn vị số phút. 
1 giờ 30 phút = 1*60 + 30 = 90 phút

Bước 2: Sử dụng công thức vận tốc = quãng đường / thời gian để tính quãng đường.
Trong trường hợp này, chúng ta cần tìm quãng đường (d), và chúng ta đã biết vận tốc (v) là 14 km/giờ và thời gian (t) là 90 phút. 
Do đó, quãng đường (d) = 14 km/giờ * 90 phút / 60 = 21 km

Đáp án: 21
```

NHÃN: dung

### B-05 · t000004-a0

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 25 m, chiều rộng 11 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 275 m²

```text
Để tính diện tích của mảnh vườn hình chữ nhật, chúng ta sử dụng công thức tính diện tích của hình chữ nhật:

Diện tích = Chiều dài x Chiều rộng

Đổi lại số liệu đã cho vào công thức trên:

Diện tích = 25 m x 11 m

Tính toán:

Diện tích = 275 m²

Đáp án: 275
```

NHÃN: dung

### B-06 · t000005-a1

**Đề** (hinh_chu_nhat, d=3): Một mảnh vườn hình chữ nhật có chu vi 112 m, chiều dài hơn chiều rộng 18 m. Người ta làm một lối đi rộng 1 m chạy sát quanh bên trong mảnh vườn, phần còn lại để trồng rau. Tính diện tích phần trồng rau (đơn vị m²).

**Đáp án đúng:** 595 m²

```text
Để giải bài toán này, chúng ta sẽ làm theo những bước sau:

1) Xác định kích thước của mảnh vườn:
- Giả sử chiều rộng của mảnh vườn là \(x\) m.
- Chiều dài của mảnh vườn là \(x + 18\) m.

2) Tính tổng chiều dài và chiều rộng của mảnh vườn:
- Chiều dài và chiều rộng của mảnh vườn cộng lại sẽ bằng chu vi mảnh vườn chia cho 2.
- Chu vi của mảnh vườn là 112 m.
- Do đó, chiều dài và chiều rộng cộng lại là \(112 / 2 = 56\) m.
- Vậy \(x + (x + 18) = 56\).

3) Tính toán kích thước của mảnh vườn:
- \(2x + 18 = 56\)
- \(2x = 38\)
- \(x = 19\)
- Chiều rộng \(x = 19\) m.
- Chiều dài \(x + 18 = 19 + 18 = 37\) m.

4) Tính diện tích của mảnh vườn:
- Chiều dài \(= 37\) m.
- Chiều rộng \(= 19\) m.
- Diện tích \(= 37 \times 19 = 703\) m².

5) Tính diện tích phần đất được sử dụng để trồng rau:
- Kích thước mảnh vườn trước khi làm lối đi là 37 m x 19 m = 703 m².
- Chiều rộng của mảnh vườn khi làm lối đi là 19 - 1 = 18 m (1 m trên mỗi bên).
- Chiều dài của mảnh vườn khi làm lối đi là 37 - 1 = 36 m (1 m trên mỗi bên).
- Diện tích phần đất trồng rau \(= 36 \times 18 = 648\) m².

Đáp án: 648
```

NHÃN: sai

### B-07 · t000013-a0

**Đề** (hinh_chu_nhat, d=2): Một mảnh vườn hình chữ nhật có chu vi 130 m, chiều dài hơn chiều rộng 7 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1044 m²

```text
Để giải bài toán này, chúng ta hãy phân tích từng bước:

1) Đặt biến:
- Giả sử chiều rộng của mảnh vườn là x (m)
- Chiều dài của mảnh vườn sẽ là x + 7 (m), vì chiều dài hơn chiều rộng 7m

2) Chu vi của hình chữ nhật là 2*(chiều dài + chiều rộng)
- Điều này giúp ta có phương trình: 2(x + x + 7) = 130
- Thu gọn phương trình: 4x + 14 = 130
- Từ đó: 4x = 116
- Xét: x = 29

3) Từ đó ta có chiều rộng = 29 m và chiều dài = 29 + 7 = 36 m

4) Đặt hình chữ nhật đó ra một ô vuông, diện tích của nó là: 
- Chiều dài * Chiều rộng = 36 * 29

5) Tính toán:
- Chiều dài * Chiều rộng = 36 * 29 = 1044 m²

Đáp án: 1044 m²
```

NHÃN: dung

### B-08 · t000013-a3

**Đề** (hinh_chu_nhat, d=2): Một mảnh vườn hình chữ nhật có chu vi 130 m, chiều dài hơn chiều rộng 7 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 1044 m²

```text
Để giải bài toán này, chúng ta sẽ làm theo các bước sau:

Bước 1: Gọi chiều dài của mảnh vườn là x (m), chiều rộng là y (m).

Bước 2: Tính chu vi của mảnh vườn:
    Chu vi = 2 * (chiều dài + chiều rộng)
    130 = 2 * (x + y)

    Điều này có nghĩa là:
    x + y = 65

Bước 3: Chiều dài hơn chiều rộng 7m:
    x = y + 7

Bước 4: Thay x = y + 7 vào x + y = 65:
    (y + 7) + y = 65
    2y + 7 = 65
    2y = 58
    y = 29

Bước 5: Tính chiều dài x:
    x = y + 7
    x = 29 + 7
    x = 32

Bước 6: Tính diện tích của mảnh vườn:
    Diện tích = chiều dài * chiều rộng
    Diện tích = 32 * 29 = 928 (m²)

Đáp án: 928
```

NHÃN: sai

### B-09 · t000014-a0

**Đề** (tiet_kiem, d=1): Ban đầu Tùng có 200.000 đồng. Mỗi tuần Tùng để dành thêm 50.000 đồng. Hỏi sau 10 tuần Tùng có tất cả bao nhiêu đồng?

**Đáp án đúng:** 700000 đồng

```text
Bước 1: Tùng ban đầu có 200.000 đồng.
Bước 2: Mỗi tuần Tùng thêm 50.000 đồng vào số tiền ban đầu. Như vậy sau 10 tuần, Tùng sẽ được cộng thêm 50.000 đồng * 10 tuần = 500.000 đồng.
Bước 3: Tổng số tiền Tùng có sau 10 tuần là 200.000 đồng + 500.000 đồng = 700.000 đồng.
Bước 4: Khi tính tổng số tiền, không cần tính lãi suất, chỉ cần cộng tiền gốc với tiền lãi.

Đáp án: 700.000 đồng
```

NHÃN: dung

### B-10 · t000014-a3

**Đề** (tiet_kiem, d=1): Ban đầu Tùng có 200.000 đồng. Mỗi tuần Tùng để dành thêm 50.000 đồng. Hỏi sau 10 tuần Tùng có tất cả bao nhiêu đồng?

**Đáp án đúng:** 700000 đồng

```text
Bước 1: Tính tổng số tiền Tùng để dành trong 10 tuần.
Tùng đã để dành thêm 50.000 đồng mỗi tuần. Vì vậy, trong 10 tuần, Tùng sẽ để dành:
50.000 đồng/ tuần * 10 tuần = 500.000 đồng

Bước 2: Tính tổng số tiền Tùng có sau 10 tuần.
Tùng đã có ban đầu 200.000 đồng và trong 10 tuần, Tùng đã để dành thêm 500.000 đồng. Tóm lại, sau 10 tuần, Tùng có:
200.000 đồng + 500.000 đồng = 700.000 đồng

Đáp án: 700.000 đồng
```

NHÃN: dung

### B-11 · t000016-a2

**Đề** (tien_thoi, d=2): Nam mua 3 hộp bút màu, mỗi hộp giá 16.000 đồng; 2 cuốn truyện, mỗi cuốn giá 15.000 đồng. Nam đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại Nam bao nhiêu đồng?

**Đáp án đúng:** 22000 đồng

```text
Bước 1: Tính tổng số tiền Nam mua được.
- 3 hộp bút với mỗi hộp giá 16.000 đồng: 3 x 16.000 = 48.000 đồng
- 2 cuốn truyện với mỗi cuốn giá 15.000 đồng: 2 x 15.000 = 30.000 đồng

Tổng tiền Nam cần trả: 48.000 + 30.000 = 78.000 đồng.

Bước 2: Nam đưa cho người bán tờ tiền 100.000 đồng. Vậy, số tiền Nam đưa vượt quá số tiền cần trả là 100.000 - 78.000 = 22.000 đồng.

Bước 3: Người bán phải trả lại Nam số tiền thừa là 22.000 đồng.

Đáp án: 22.000 đồng
```

NHÃN: dung

### B-12 · t000019-a0

**Đề** (chuyen_dong, d=3): Quãng đường AB dài 73 km. Một xe máy đi từ A về B với vận tốc 49 km/giờ. Sau 30 phút, một ô tô đi từ B về A với vận tốc 48 km/giờ. Hôm đó trời nắng, nhiệt độ khoảng 20 độ C. Hỏi sau bao nhiêu phút kể từ lúc xe đi từ A khởi hành thì hai xe gặp nhau?

**Đáp án đúng:** 60 phút

```text
Để giải bài toán này, chúng ta cần xác định thời gian mà xe máy và ô tô gặp nhau. 

Đầu tiên, ta xác định khoảng cách mà xe máy đã đi được trong 30 phút, sau khi xe ô tô bắt đầu đi từ B về A. Vận tốc của xe máy là 49 km/giờ, nên trong 30 phút (hay 0,5 giờ) xe máy đi được:
\[ \text{Khoảng cách} = 49 \, \text{km/giờ} \times 0,5 \, \text{giờ} = 24,5 \, \text{km} \]

Điểm B sẽ cách xa B 24,5 km. Khi ô tô từ B đi về A, từ điểm này, xe máy từ A đang đi tới B. Tính tổng khoảng cách hai xe cần đi là 73 km + 24,5 km = 97,5 km.

Hiện tại, xe ô tô đi từ B về A, còn xe máy đi từ A về B. Tuy nhiên, xe ô tô đang đi trước xe máy. Vận tốc của xe ô tô là 48 km/giờ, và xe máy là 49 km/giờ.

Chúng ta xác định thời gian mà hai xe gặp nhau bằng cách sử dụng công thức tổng quãng đường chia cho tổng vận tốc:
\[ \text{Vận tốc tổng} = 48 \, \text{km/giờ} + 49 \, \text{km/giờ} = 97 \, \text{km/giờ} \]
\[ \text{Thời gian} = \frac{\text{Khoảng cách}}{\text{Vận tốc tổng}} = \frac{97,5 \, \text{km}}{97 \, \text{km/giờ}} = 1, \text{giờ} \approx 60 \, \text{phút} \]

Thời gian mà xe máy đã đi từ A là 30 phút + 60 phút = 90 phút.

Như vậy, hai xe sẽ gặp nhau sau 90 phút kể từ lúc xe máy khởi hành từ A.
```

NHÃN: sai

### B-13 · t000021-a1

**Đề** (tien_thoi, d=1): Tùng mua 4 cuốn truyện, mỗi cuốn giá 17.000 đồng. Tùng đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại Tùng bao nhiêu đồng?

**Đáp án đúng:** 32000 đồng

```text
Bước 1: Tính tổng giá tiền của 4 cuốn truyện là: 4 x 17.000 = 68.000 đồng.
Bước 2: Tùng đưa cho người bán là 100.000 đồng. Người bán phải trả lại Tùng số tiền: 100.000 - 68.000 = 32.000 đồng.
Đáp án: 32.000 đồng
```

NHÃN: dung

### B-14 · t000021-a2

**Đề** (tien_thoi, d=1): Tùng mua 4 cuốn truyện, mỗi cuốn giá 17.000 đồng. Tùng đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại Tùng bao nhiêu đồng?

**Đáp án đúng:** 32000 đồng

```text
Bước 1: Tính tổng giá tiền của 4 cuốn truyện.
Giá 1 cuốn truyện = 17.000 đồng
Tổng giá tiền 4 cuốn truyện = 4 x 17.000 đồng = 68.000 đồng

Bước 2: Tính số tiền người bán cần trả lại cho khách hàng.
Tùng đưa cho người bán 100.000 đồng
Số tiền cần trả lại = 100.000 đồng - 68.000 đồng = 32.000 đồng

Đáp án: 32.000 đồng
```

NHÃN: dung

### B-15 · t000027-a0

**Đề** (tien_thoi, d=3): Mai mua 3 cây bút, mỗi cây giá 21.500 đồng; 8 cuốn truyện, mỗi cuốn giá 15.000 đồng; 2 quyển vở, mỗi quyển giá 23.000 đồng. Mai đưa cho người bán tờ tiền 500.000 đồng. Hôm đó trời nắng, nhiệt độ khoảng 25 độ C. Hỏi người bán phải trả lại Mai bao nhiêu đồng?

**Đáp án đúng:** 269500 đồng

```text
Bước 1: Tính tổng chi phí mua bút.
Mai mua 3 cây bút, mỗi cây giá 21.500 đồng.
3 x 21.500 = 64.500 đồng

Bước 2: Tính tổng chi phí mua truyện.
Mai mua 8 cuốn truyện, mỗi cuốn giá 15.000 đồng.
8 x 15.000 = 120.000 đồng

Bước 3: Tính tổng chi phí mua vở.
Mai mua 2 quyển vở, mỗi quyển giá 23.000 đồng.
2 x 23.000 = 46.000 đồng

Bước 4: Tổng số tiền Mai cần phải trả.
64.500 + 120.000 + 46.000 = 228.500 đồng

Bước 5: Tính số tiền Mai đưa và số tiền người bán trả lại.
Mai đưa 500.000 đồng
228.500 đồng người bán trả lại Mai
500.000 - 228.500 = 271.500 đồng

Đáp án: 271.500 đồng
```

NHÃN: sai

### B-16 · t000027-a1

**Đề** (tien_thoi, d=3): Mai mua 3 cây bút, mỗi cây giá 21.500 đồng; 8 cuốn truyện, mỗi cuốn giá 15.000 đồng; 2 quyển vở, mỗi quyển giá 23.000 đồng. Mai đưa cho người bán tờ tiền 500.000 đồng. Hôm đó trời nắng, nhiệt độ khoảng 25 độ C. Hỏi người bán phải trả lại Mai bao nhiêu đồng?

**Đáp án đúng:** 269500 đồng

```text
Bước 1: Tính tổng giá của các sản phẩm mà Mai mua.
   - Giá bút: 3 x 21.500 đồng = 64.500 đồng
   - Giá truyện: 8 x 15.000 đồng = 120.000 đồng
   - Giá vở: 2 x 23.000 đồng = 46.000 đồng

Bước 2: Tổng tiền Mai phải trả cho người bán.
   - Tổng tiền = 64.500 + 120.000 + 46.000 = 230.500 đồng

Bước 3: Tính số tiền Mai đưa cho người bán và số tiền người bán cần trả lại cho Mai.
   - Tiền Mai đưa: 500.000 đồng
   - Tiền người bán cần trả lại: 500.000 đồng - 230.500 đồng = 269.500 đồng

Đáp án: 269.500 đồng
```

NHÃN: dung

### B-17 · t000028-a1

**Đề** (tuoi, d=1): Năm nay Chi 12 tuổi, mẹ hơn Chi 25 tuổi. Hỏi 5 năm nữa mẹ của Chi bao nhiêu tuổi?

**Đáp án đúng:** 42 tuổi

```text
Bước 1: Đánh giá thông tin đã cho
- Chi hiện tại 12 tuổi
- Mẹ hơn Chi 25 tuổi nên mẹ hiện tại là 12 + 25 = 37 tuổi

Bước 2: Tìm tuổi của mẹ sau 5 năm
- Nếu hiện tại mẹ của Chi là 37 tuổi thì sau 5 năm mẹ của Chi sẽ là: 37 + 5 = 42 tuổi

Lời giải:
- Hiện tại Chi 12 tuổi, mẹ của Chi hơn Chi 25 tuổi nên mẹ của Chi hiện tại là 37 tuổi.
- Sau 5 năm, mẹ của Chi sẽ lớn thêm 5 tuổi nữa.
- Do đó, 5 năm nữa mẹ của Chi sẽ là 42 tuổi.

Đáp án: 42
```

NHÃN: dung

### B-18 · t000030-a1

**Đề** (hinh_chu_nhat, d=3): Một mảnh vườn hình chữ nhật có chu vi 112 m, chiều dài hơn chiều rộng 2 m. Người ta làm một lối đi rộng 3 m chạy sát quanh bên trong mảnh vườn, phần còn lại để trồng rau. Tính diện tích phần trồng rau (đơn vị m²).

**Đáp án đúng:** 483 m²

```text
Để giải bài toán này, chúng ta sẽ thực hiện các bước sau:

1) **Tính độ dài và chiều rộng của mảnh vườn:**
   - Cho độ dài của mảnh vườn là d, chiều rộng là w.
   - Chu vi = 2(d + w) = 112 m.
   - Từ điều kiện: d = w + 2.
   
   Thay d = w + 2 vào công thức chu vi:
   2((w + 2) + w) = 112 
   2(2w + 2) = 112 
   4w + 4 = 112 
   4w = 108 
   w = 27 
   d = w + 2 = 27 + 2 = 29
   
   Vậy chiều dài là 29 m, chiều rộng là 27 m.

2) **Tính diện tích của mảnh vườn:**
   Diện tích = d * w = 29 * 27 = 783 m².

3) **Tính kích thước của mảnh vườn khi thêm lối đi:**
   Khi thêm lối đi rộng 3 m ở cả hai bên, độ dài mới sẽ là (29 + 2*3) = 35 m và chiều rộng mới là (27 + 2*3) = 33 m.

4) **Tính diện tích của mảnh vườn khi không có lối đi:**
   Diện tích = 35 * 33 = 1155 m².

5) **Tính diện tích phần trồng rau:**
   Phần trồng rau = Diện tích của mảnh vườn không có lối đi - Diện tích của mảnh vườn có lối đi = 1155 - 783 = 372 m².

Vậy, diện tích phần trồng rau là 372 m².
```

NHÃN: sai

### B-19 · t000032-a1

**Đề** (giam_gia, d=1): Một đôi giày có giá 558.000 đồng. Cửa hàng giảm giá 20%. Hỏi giá đôi giày sau khi giảm là bao nhiêu đồng?

**Đáp án đúng:** 446400 đồng

```text
Bước 1: Tìm giá trị ban đầu của giày sau khi giảm 20%.
Giá trị ban đầu = Giá trị ban đầu - (Giá trị ban đầu * Chiết khấu)
Giá trị ban đầu = 558.000 - (558.000 * 20%)

Bước 2: Tính giá trị ban đầu.
558.000 * 20% = 558.000 * 0.20 = 111.600

Giá trị ban đầu = 558.000 - 111.600 = 446.400 đồng

Đáp án: 446.400 đồng
```

NHÃN: dung

### B-20 · t000032-a3

**Đề** (giam_gia, d=1): Một đôi giày có giá 558.000 đồng. Cửa hàng giảm giá 20%. Hỏi giá đôi giày sau khi giảm là bao nhiêu đồng?

**Đáp án đúng:** 446400 đồng

```text
Đầu tiên, ta cần tính giá giảm, sau đó trừ đi giá giảm để tìm ra giá sau khi giảm.

Giá giảm được tính như sau: 20% của 558.000 đồng.

Giá giảm = 20/100 * 558.000 = 111.600 đồng

Sau khi giảm giá, giá của đôi giày sẽ là: 558.000 - 111.600 = 446.400 đồng

Đáp án: 446.400 đồng
```

NHÃN: dung

### B-21 · t000037-a0

**Đề** (tiet_kiem, d=3): Ban đầu trong ống heo của Bình có 190.000 đồng. Mỗi tuần Bình bỏ thêm 50.000 đồng vào ống heo. Nhưng cứ vào cuối tuần thứ 4, thứ 8, thứ 12, ... (cứ 4 tuần một lần) Bình lại lấy ra 60.000 đồng để mua sách. Nam có 9 người bạn thân. Tính số tiền vào cuối mỗi tuần, sau khi đã lấy tiền mua sách (nếu có). Hỏi sau ít nhất bao nhiêu tuần thì trong ống heo có từ 390.000 đồng trở lên?

**Đáp án đúng:** 6 tuần

```text
Để giải bài toán này, chúng ta sẽ tính từng bước số tiền trong ống heo của Bình sau mỗi tuần, với điều kiện Bình sẽ lấy ra 60.000 đồng sau mỗi 4 tuần.

Bình ban đầu có 190.000 đồng trong ống heo.

### Bước 1: sau 1 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tính số tiền sau 1 tuần: 190.000 + 50.000 = 240.000 đồng.

### Bước 2: sau 2 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 2 tuần: 240.000 + 50.000 = 290.000 đồng.

### Bước 3: sau 3 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 3 tuần: 290.000 + 50.000 = 340.000 đồng.

### Bước 4: sau 4 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 4 tuần: 340.000 + 50.000 = 390.000 đồng.
- Bình lấy ra 60.000 đồng để mua sách.
- Tổng tiền sau khi lấy ra 60.000 đồng: 390.000 - 60.000 = 330.000 đồng.

### Bước 5: sau 5 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 5 tuần: 330.000 + 50.000 = 380.000 đồng.

### Bước 6: sau 6 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 6 tuần: 380.000 + 50.000 = 430.000 đồng.
- Bình lấy ra 60.000 đồng để mua sách.
- Tổng tiền sau khi lấy ra 60.000 đồng: 430.000 - 60.000 = 370.000 đồng.

### Bước 7: sau 7 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 7 tuần: 370.000 + 50.000 = 420.000 đồng.

### Bước 8: sau 8 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 8 tuần: 420.000 + 50.000 = 470.000 đồng.
- Bình lấy ra 60.000 đồng để mua sách.
- Tổng tiền sau khi lấy ra 60.000 đồng: 470.000 - 60.000 = 410.000 đồng.

### Bước 9: sau 9 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 9 tuần: 410.000 + 50.000 = 460.000 đồng.

### Bước 10: sau 10 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 10 tuần: 460.000 + 50.000 = 510.000 đồng.
- Bình lấy ra 60.000 đồng để mua sách.
- Tổng tiền sau khi lấy ra 60.000 đồng: 510.000 - 60.000 = 450.000 đồng.

### Bước 11: sau 11 tuần
- Bình bỏ thêm 50.000 đồng vào ống heo.
- Tổng tiền sau 11 tuần: 450.000 + 50.000 = 500.000 đồng.

### Bước 1
```

NHÃN: sai

### B-22 · t000037-a1

**Đề** (tiet_kiem, d=3): Ban đầu trong ống heo của Bình có 190.000 đồng. Mỗi tuần Bình bỏ thêm 50.000 đồng vào ống heo. Nhưng cứ vào cuối tuần thứ 4, thứ 8, thứ 12, ... (cứ 4 tuần một lần) Bình lại lấy ra 60.000 đồng để mua sách. Nam có 9 người bạn thân. Tính số tiền vào cuối mỗi tuần, sau khi đã lấy tiền mua sách (nếu có). Hỏi sau ít nhất bao nhiêu tuần thì trong ống heo có từ 390.000 đồng trở lên?

**Đáp án đúng:** 6 tuần

```text
Để giải bài toán này, chúng ta cần tính toán số tiền trong ống heo sau mỗi tuần và xem khi nào số tiền vượt quá 390.000 đồng.

Bước 1: Bắt đầu có 190.000 đồng, sau mỗi tuần thêm 50.000 đồng, nhưng mỗi 4 tuần, sau khi mua sách, số tiền giảm thêm 60.000 đồng.

Bước 2: Đầu tiên tính số tiền sau 1 tuần:
   190.000 + 50.000 = 240.000 đồng

Bước 3: Đầu tiên sau 2 tuần:
   240.000 + 50.000 = 290.000 đồng

Bước 4: Sau 3 tuần:
   290.000 + 50.000 = 340.000 đồng

Bước 5: Sau 4 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   340.000 - 60.000 = 280.000 đồng

Bước 6: Sau 5 tuần:
   280.000 + 50.000 = 330.000 đồng

Bước 7: Sau 6 tuần:
   330.000 + 50.000 = 380.000 đồng

Bước 8: Sau 7 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   380.000 - 60.000 = 320.000 đồng

Bước 9: Sau 8 tuần:
   320.000 + 50.000 = 370.000 đồng

Bước 10: Sau 9 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   370.000 - 60.000 = 310.000 đồng

Bước 11: Sau 10 tuần:
   310.000 + 50.000 = 360.000 đồng

Bước 12: Sau 11 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   360.000 - 60.000 = 300.000 đồng

Bước 13: Sau 12 tuần:
   300.000 + 50.000 = 350.000 đồng

Bước 14: Sau 13 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   350.000 - 60.000 = 290.000 đồng

Bước 15: Sau 14 tuần:
   290.000 + 50.000 = 340.000 đồng

Bước 16: Sau 15 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   340.000 - 60.000 = 280.000 đồng

Bước 17: Sau 16 tuần:
   280.000 + 50.000 = 330.000 đồng

Bước 18: Sau 17 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   330.000 - 60.000 = 270.000 đồng

Bước 19: Sau 18 tuần:
   270.000 + 50.000 = 320.000 đồng

Bước 20: Sau 19 tuần (sau khi lấy ra 60.000 đồng để mua sách):
   320.000 - 60.000 = 260.000 đồng

Bước 21: Sau 19 tuần (sau khi lấy ra 60.000 đồng để mua sách):
```

NHÃN: sai

### B-23 · t000038-a1

**Đề** (tien_thoi, d=3): Minh mua 3 hộp sữa, mỗi hộp giá 13.500 đồng; 9 gói bánh, mỗi gói giá 13.500 đồng; 2 quyển vở, mỗi quyển giá 21.000 đồng. Minh đưa cho người bán tờ tiền 500.000 đồng. Hỏi người bán phải trả lại Minh bao nhiêu đồng?

**Đáp án đúng:** 296000 đồng

```text
Bước 1: Tính tổng tiền Minh cần trả cho sữa.

3 hộp sữa, mỗi hộp giá 13.500 đồng
3 x 13.500 = 40.500 đồng

Bước 2: Tính tổng tiền Minh cần trả cho bánh.

9 gói bánh, mỗi gói giá 13.500 đồng
9 x 13.500 = 121.500 đồng

Bước 3: Tính tổng tiền Minh cần trả cho vở.

2 quyển vở, mỗi quyển giá 21.000 đồng
2 x 21.000 = 42.000 đồng

Bước 4: Tổng tiền Minh cần trả cho tất cả các hàng hóa.

40.500 (sữa) + 121.500 (bánh) + 42.000 (vở) = 204.000 đồng

Bước 5: Minh đưa cho người bán là 500.000 đồng.

500.000 - 204.000 = 296.000 đồng

Đáp án: 296.000 đồng
```

NHÃN: dung

### B-24 · t000038-a3

**Đề** (tien_thoi, d=3): Minh mua 3 hộp sữa, mỗi hộp giá 13.500 đồng; 9 gói bánh, mỗi gói giá 13.500 đồng; 2 quyển vở, mỗi quyển giá 21.000 đồng. Minh đưa cho người bán tờ tiền 500.000 đồng. Hỏi người bán phải trả lại Minh bao nhiêu đồng?

**Đáp án đúng:** 296000 đồng

```text
Bước 1: Tính tổng tiền sữa
3 hộp sữa, mỗi hộp giá 13.500 đồng
3 x 13.500 = 40.500 đồng

Bước 2: Tính tổng tiền bánh
9 gói bánh, mỗi gói giá 13.500 đồng
9 x 13.500 = 121.500 đồng

Bước 3: Tính tổng tiền vở
2 quyển vở, mỗi quyển giá 21.000 đồng
2 x 21.000 = 42.000 đồng

Bước 4: Tổng số tiền Minh cần trả
40.500 (sữa) + 121.500 (bánh) + 42.000 (vở) = 204.000 đồng

Bước 5: Minh đưa cho người bán 500.000 đồng
500.000 - 204.000 = 296.000 đồng

Đáp án: 296.000 đồng
```

NHÃN: dung

### B-25 · t000042-a1

**Đề** (chuyen_dong, d=3): Quãng đường AB dài 149 km. Một ô tô đi từ A về B với vận tốc 51 km/giờ. Sau 15 phút, một ô tô đi từ B về A với vận tốc 58 km/giờ. Lớp của Bình có 17 học sinh. Hỏi sau bao nhiêu phút kể từ lúc xe đi từ A khởi hành thì hai xe gặp nhau?

**Đáp án đúng:** 90 phút

```text
Đầu tiên, chúng ta xác định tổng thời gian mà ô tô từ A đi đến B cần phải đi để tính được quãng đường mà ô tô từ B cần đi khi hai xe gặp nhau. Ô tô từ A đi với vận tốc 51 km/giờ. Quãng đường AB dài 149 km, nên ô tô từ A cần 149/51 giờ để đi từ A đến B.

Khi ô tô từ A đi, sau 15 phút (hoặc 0,25 giờ), ô tô từ B mới bắt đầu đi. Vì vậy, ô tô từ B đi 149 km trong thời gian 149/58 giờ. Tổng thời gian mà ô tô từ B đi là 0,25 giờ + 149/58 giờ.

Để tìm ra thời gian hai xe gặp nhau, chúng ta cần tìm thời gian tổng cộng mà ô tô từ B đi. Thời gian mà ô tô từ A đi là 149/51 giờ. Khi cả hai xe gặp nhau, tổng thời gian mà ô tô từ B đi sẽ bằng tổng thời gian mà ô tô từ A đi cộng với thời gian mà ô tô từ B đi.

Ta có thể lập phương trình như sau:
(149/51) + (0,25 + 149/58) = tổng thời gian

Đặt tổng thời gian là t (tổng thời gian), chúng ta cần giải phương trình này. Tuy nhiên, để làm gọn công thức, ta cần chuyển đổi lại. 

Thay 0,25 thành 15/60 (để mọi người dễ tính hơn khi cộng số).

(149/51) + (15/60 + 149/58) = t

Giải phương trình, ta tìm ra tổng thời gian t. 
Tổng thời gian t = (149/51) + (15/60 + 149/58)

Đến đây, ta cần tính toán cụ thể. Thay các giá trị vào, ta có:
t = (149/51) + (0,25 + 149/58)
t = (149/51) + (15/60 + 149/58)

Đây là một phép tính phức tạp và cần tính toán từng bước. Ta cần làm việc cụ thể để tìm ra thời gian tổng cộng.

Thay vào và tính toán:
t = (149/51) + (15/60 + 149/58)
= (149/51) + (15/60 + 149/58)
= (149/51) + (0,25 + 149/58)
= (149/51) + (0,25 + 2.54286)
= (149/51) + (2.54736)
= 29.0996 + 2.54736
= 41.647

Vì vậy, thời gian tổng cộng mà ô tô từ A đi và ô tô từ B đi là khoảng 41,647 giờ. 

Sau đó, ta cần tính thời gian mà ô tô từ A đi từ A đến điểm gặp gỡ. Thời gian này bằng tổng thời gian trừ thời gian mà ô tô từ B đi.

Thời gian mà ô tô từ A đi từ A đến điểm gặp gỡ là 149/51 * (1 - 0,25/149/58).

Để làm rõ, ta cần tính:
149/51 * (1 - 0,25/149/58)
= 149/51 * (1 - 0,25 * 58/149)
= 149/51 * (1 - 14.5/149)
= 149/51 * (1 - 1/10.35)
= 149/51 * (1 - 0.00968)
= 149/51 * 0.99032

Đặt vào và tính toán:
149/51 * 0.99032 = 2.9096

Vậy, từ lúc xe đi từ A khởi hành, sau khoảng 29.0996 giờ từ khi ô tô từ B bắt đầu di
```

NHÃN: sai

### B-26 · t000045-a0

**Đề** (tien_thoi, d=2): Nam mua 4 hộp bút màu, mỗi hộp giá 12.500 đồng; 2 quyển vở, mỗi quyển giá 4.000 đồng. Nam đưa cho người bán tờ tiền 100.000 đồng. Lớp của Nam có 10 học sinh. Hỏi người bán phải trả lại Nam bao nhiêu đồng?

**Đáp án đúng:** 42000 đồng

```text
Bước 1: Tính tổng chi phí mua bút và vở
- Chi phí mua 4 hộp bút: 4 hộp x 12.500 đồng/hộp = 50.000 đồng
- Chi phí mua 2 quyển vở: 2 quyển x 4.000 đồng/quyển = 8.000 đồng
- Tổng chi phí: 50.000 đồng + 8.000 đồng = 58.000 đồng

Bước 2: Tính số tiền Nam đưa và số tiền Nam phải trả lại
- Số tiền Nam đưa: 100.000 đồng
- Số tiền Nam phải trả lại: 100.000 đồng - 58.000 đồng = 42.000 đồng

Đáp án: 42.000 đồng
```

NHÃN: dung

### B-27 · t000045-a1

**Đề** (tien_thoi, d=2): Nam mua 4 hộp bút màu, mỗi hộp giá 12.500 đồng; 2 quyển vở, mỗi quyển giá 4.000 đồng. Nam đưa cho người bán tờ tiền 100.000 đồng. Lớp của Nam có 10 học sinh. Hỏi người bán phải trả lại Nam bao nhiêu đồng?

**Đáp án đúng:** 42000 đồng

```text
Bước 1: Tính tổng số tiền Nam đã trả cho người bán:
- Tiền cho 4 hộp bút: 4 x 12.500 đồng = 50.000 đồng
- Tiền cho 2 quyển vở: 2 x 4.000 đồng = 8.000 đồng
- Tổng tiền Nam đã trả: 50.000 đồng + 8.000 đồng = 58.000 đồng

Bước 2: Tính số tiền Nam còn thừa sau khi trả:
- Số tiền Nam đưa cho người bán: 100.000 đồng
- Số tiền Nam phải trả lại: 100.000 đồng - 58.000 đồng = 42.000 đồng

Đáp án: 42.000 đồng
```

NHÃN: dung

### B-28 · t000046-a3

**Đề** (tien_thoi, d=1): An mua 3 chiếc thước, mỗi chiếc giá 18.000 đồng. An đưa cho người bán tờ tiền 100.000 đồng. Hỏi người bán phải trả lại An bao nhiêu đồng?

**Đáp án đúng:** 46000 đồng

```text
Bước 1: Tính tổng giá trị của 3 chiếc thước.
   Tổng giá trị = 18.000 đồng/chiếc × 3 chiếc = 54.000 đồng

Bước 2: Tính số tiền An đưa cho người bán hàng.
   Số tiền An đưa = 100.000 đồng

Bước 3: Tính số tiền người bán phải trả lại An.
   Số tiền trả lại = Số tiền An đưa - Tổng giá trị của thước = 100.000 đồng - 54.000 đồng = 46.000 đồng

Đáp án: 46.000 đồng
```

NHÃN: dung

### B-29 · t000049-a0

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 26 m, chiều rộng 21 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 546 m²

```text
Để tính diện tích của một mảnh vườn hình chữ nhật, ta sử dụng công thức tính diện tích của hình chữ nhật: 
Diện tích = Chiều dài × Chiều rộng

Trong bài toán này, chiều dài của mảnh vườn là 26 mét và chiều rộng là 21 mét. Do đó, ta có:
Diện tích = 26 m × 21 m

Tính toán:
Diện tích = 546 m²

Đáp án: 546
```

NHÃN: dung

### B-30 · t000049-a1

**Đề** (hinh_chu_nhat, d=1): Một mảnh vườn hình chữ nhật có chiều dài 26 m, chiều rộng 21 m. Tính diện tích mảnh vườn đó (đơn vị m²).

**Đáp án đúng:** 546 m²

```text
Để tính diện tích của mảnh vườn hình chữ nhật, chúng ta sử dụng công thức tính diện tích của hình chữ nhật là:

Diện tích = Chiều dài × Chiều rộng

Cụ thể cho mảnh vườn này:
Chiều dài = 26 m
Chiều rộng = 21 m

Thay số vào công thức, ta được:
Diện tích = 26 m × 21 m

Giá trị của diện tích là:
Diện tích = 546 m²

Đáp án: 546
```

NHÃN: dung
