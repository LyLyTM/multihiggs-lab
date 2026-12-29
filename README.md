# multihiggs-lab

Mô hình đồ chơi chính xác (exact toy models) quanh các con số headline
về multi-Higgs trong mô hình hai singlet thực (TRSM) tại máy va chạm
muon 3 TeV.

**English summary:** Exact, standard-library-only toy models around the
headline numbers of arXiv:2612.40839: h3 production reaches about
17 fb in W+W− fusion at a 3 TeV muon collider, Higgs-to-Higgs rates
reach O(1–10) fb, triple/quadruple-Higgs cascades give 0.1–0.2 fb,
one benchmark yields a 4W rate of 2 fb while sitting more than two
orders of magnitude below current LHC sensitivity, and detector-level
significances reach 5.2 and 5.3 at 1 ab⁻¹. No TRSM parameter scan,
cross-section calculation or detector simulation is reproduced.

## Nguồn số liệu

Chỉ đọc abstract của arXiv:2612.40839, "Multi-Higgs Probes of the
Two-Real-Singlet Model at a Muon Collider" (Siham El Handi, Ayoub
Hmissou, Radiya Jinani, Mostafa Nassik, Hanane Outalkadit, Larbi
Rahili, nộp 24/12/2026): TRSM mở rộng Mô hình Chuẩn bằng hai singlet
thực, ba scalar CP-even h1,2,3 trộn nhau; sản xuất h3 qua hợp nhất
W+W− tại √s = 3 TeV, h3 → h1h1 / h1h2 / h2h2 với h1 là Higgs quan sát
được. Tiết diện sản xuất đạt khoảng **17 fb**, tốc độ Higgs-to-Higgs
đạt **O(1–10) fb** (tức O(10³–10⁴) sự kiện tại **1 ab⁻¹**), sáu
topology với **4, 6, 8** hạt SM ở trạng thái cuối; cascade ba/bốn
Higgs h3 → h1h2 → 3h1 và h3 → h2h2 → 4h1 cho trạng thái kiểu 4b2W,
6b với tốc độ **0,1–0,2 fb**. **Bốn** điểm benchmark; một điểm nằm
thấp hơn độ nhạy LHC hiện tại hơn hai bậc độ lớn mà vẫn cho tốc độ
4W **2 fb**. Phân tích mức detector: bb̄ℓ⁺ℓ⁻ + E_T^miss và multi-b
đạt ý nghĩa thống kê **5,2** và **5,3** tại 1 ab⁻¹. Abstract không
nêu S/B từng kênh, hiệu suất chọn lọc, khối lượng h2/h3 tại các
benchmark hay hệ thống sai số — mọi thứ ngoài headline là hình thức
hoá tự dựng và ghi rõ như vậy.

## Phát hiện chính (kiểm chứng bằng test + benchmark)

- **Thang sự kiện tại 1 ab⁻¹:** sản xuất 17 fb → 17.000 sự kiện
  (dao động Poisson 0,77%); Higgs-to-Higgs 1–10 fb → 1.000–10.000
  (3,16–1,00%); cascade 0,1–0,2 fb → chỉ 100–200 sự kiện
  (10,00–7,07%); 4W 2 fb → 2.000. Cascade là kênh nghèo thống kê
  nhất: ngay cả trước hiệu suất detector, sai số đếm thuần đã ~1/10.
- **Ba kênh không thể cùng chạm đỉnh dải.** 3 × 10 fb = 30 fb > 17 fb
  sản xuất: các BR(h3 → h1h1/h1h2/h2h2) cạnh tranh cùng một bề rộng
  h3. Chia đều trần là 17/3 ≈ 5,67 fb/kênh. Census lưới BR bước 1/10:
  286 bộ ba khả thi (tổng ≤ 1), chỉ 90/286 bộ đặt cả ba kênh trong
  dải [1, 10] fb; bước 1/20 là 575/1771 — dải O(1–10) fb là dải của
  từng kênh riêng lẻ, không phải điểm vận hành đồng thời.
- **Tỉ lệ so sản xuất:** Higgs-to-Higgs chiếm 1/17–10/17
  (5,9–58,8%) tiết diện sản xuất; cascade chỉ 1/170–1/85
  (0,59–1,18%); 4W là 2/17 ≈ 11,8%. Cascade hiếm hơn kênh
  Higgs-to-Higgs thường 5–100 lần theo tốc độ.
- **Ý nghĩa 5,2/5,3 chỉ vừa qua ngưỡng khám phá.** Đồ chơi
  Z ∝ √L: 5σ cần L = 625/676 ≈ 0,925 ab⁻¹ (bb̄ℓℓ) và
  2500/2809 ≈ 0,890 ab⁻¹ (multi-b); 3σ cần 225/676 ≈ 0,333 và
  900/2809 ≈ 0,320 ab⁻¹. Kênh multi-b hơn bb̄ℓℓ đúng tỉ lệ 53/52,
  tiết kiệm 105/2809 ≈ 3,7% độ sáng cho cùng ngưỡng. Census lưới
  0,05–2,00 ab⁻¹: bb̄ℓℓ chạm 5σ ở 22/40 ô, multi-b 23/40 ô.
  Nếu nền cố định và Z ∝ tốc độ tín hiệu, tốc độ chỉ cần còn
  25/26 (96,2%) hay 50/53 (94,3%) là đã tụt xuống đúng 5σ — biên
  an toàn headline chỉ ~4–6% theo tốc độ, trước mọi hệ thống.
- **Định nghĩa Z quan trọng ở S/B lớn.** Đồ chơi: Z ngây thơ
  S/√B luôn cao hơn Z Asimov; tại S=52, B=100 ngây thơ cho đúng
  5,200 nhưng Asimov chỉ 4,826 (tỉ lệ 1,078); S=53, B=100 cho
  5,300 vs 4,912. Abstract không nêu S/B hay định nghĩa ý nghĩa,
  nên không suy ngược được độ bền của 5,2/5,3 từ headline.
- **Look-elsewhere đồ chơi:** 6 topology × 4 benchmark = 24 thử
  nghiệm; hiệu chỉnh Bonferroni hạ 5,2 → 4,574 và 5,3 → 4,686
  (chỉ 6 topology: 4,856/4,963). Đây là đồ chơi tự dựng — paper
  báo ý nghĩa tại benchmark/kênh đã chọn, không phải quét mù —
  nhưng cho thấy headline 5σ cục bộ không tự động là 5σ toàn cục.
- **"Dưới độ nhạy LHC >100× mà vẫn 2 fb":** nếu đọc theo thang tốc
  độ thuần tuý, ngưỡng nhạy LHC tương đương >200 fb trong cùng
  kênh — máy muon thắng nhờ môi trường sạch của hợp nhất W+W−,
  không nhờ tốc độ thô; abstract không cho con số LHC cụ thể nên
  đây chỉ là chặn thang, không phải so sánh detector.

## Chạy

```bash
python3 -m unittest discover -s tests -v
PYTHONPATH=. python3 benchmarks/bench.py
```

Thư viện chuẩn thuần Python, số học chính xác bằng `Fraction` ở mọi
chỗ có thể. Giấy phép MIT.
