# STOCK REPORT GENERATOR - HƯỚNG DẪN HOÀN CHỈNH

## ✅ DỰ ÁN ĐÃ HOÀN THÀNH

Ứng dụng Python báo cáo chứng khoán hoàn chỉnh với 2 metrics chính:

### 🟠 **PM (Percentage Change)** - Cột màu CAM
```
Công thức: PM = ((Giá đóng cửa - Giá mở cửa) / Giá mở cửa) × 100%
Ý nghĩa: Phần trăm thay đổi giá trong ngày
```

### 🟣 **PNAB (Percentage Net Aggressive Volume)** - Cột màu TÍM
```
Công thức: PNAB = ((Mua chủ động - Bán chủ động) / (Mua chủ động + Bán chủ động)) × 100%
Ý nghĩa: Khối lượng giao dịch ròng (mua/bán chủ động)
```

---

## 📁 CÁC FILE TRONG DỰ ÁN

| File | Mô tả |
|------|------|
| **stock_report.py** | File chính chứa lớp StockReportGenerator |
| **run_report.py** | Script tương tác - Nhập danh sách mã tùy chỉnh |
| **examples.py** | 6 ví dụ sử dụng nâng cao |
| **config.py** | Cấu hình màu sắc, danh sách mã, công thức |
| **QUICKSTART.py** | Hướng dẫn nhanh |
| **README.md** | Tài liệu chi tiết (5000+ từ) |
| **requirements.txt** | Danh sách thư viện: pandas, numpy, vnstock |
| **stock_report.html** | Báo cáo HTML được tạo (đẹp mắt, responsive) |

---

## 🚀 CÁCH CHẠY NHANH

### **Cách 1: Chạy với mã mặc định**
```bash
python stock_report.py
```
→ Tạo báo cáo cho: HPG, VCB, FPT, VNM, TCB
→ Output: `stock_report.html`

### **Cách 2: Script tương tác**
```bash
python run_report.py
```
→ Nhập danh sách mã theo dấu phẩy
→ Nhập tên file output
→ Output: Báo cáo HTML tùy chỉnh

### **Cách 3: Sử dụng trong Python**
```python
from stock_report import StockReportGenerator

gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB', 'FPT'])
gen.generate_html_report('my_report.html')
```

### **Cách 4: Xem ví dụ nâng cao**
```bash
python examples.py
```
→ 6 ví dụ khác nhau từ cơ bản đến nâng cao

---

## 🎯 CHỨC NĂNG CHÍNH

### **1. Lấy Dữ Liệu**
- Từ vnstock API (dữ liệu thực từ sàn chứng khoán)
- Fallback dữ liệu mô phỏng nếu API gặp lỗi

### **2. Tính Toán**
- PM: Thay đổi phần trăm giá
- PNAB: Tỷ lệ khối lượng mua/bán chủ động

### **3. Xuất Báo Cáo**
- HTML đẹp mắt với gradient header
- Bảng dữ liệu chuyên nghiệp
- Thống kê tóm tắt
- Responsive (mobile-friendly)
- Hỗ trợ tiếng Việt hoàn toàn

---

## 📊 DANH SÁCH MÃ PHỔ BIẾN

### Ngân Hàng
- VCB (Vietcombank)
- TCB (Techcombank)
- BID (BIDV)
- MBB (MB Bank)

### Công Nghệ
- FPT (FPT Software)
- MWG (Điện máy Xanh)
- MSN (Masteel)

### Năng Lượng
- GAS (PV Gas)
- REE (REE)
- PLX (Petrolimex)

### Bất Động Sản
- VHM (Vinhomes)
- PDR (Phat Dat Real Estate)

### Tiêu Dùng
- VNM (Vinamilk)
- SAB (Sabeco)
- PNJ (PNJ Jewelry)

---

## 🎨 GIAO DIỆN BÁO CÁO

Báo cáo HTML bao gồm:

1. **Header** - Tiêu đề gradient đẹp mắt
2. **Info Bar** - Ngày tạo, tổng mã, nguồn dữ liệu
3. **Legend** - Chú thích: PM (cam) & PNAB (tím)
4. **Bảng dữ liệu**
   - Cột 1: Mã Chứng Khoán
   - Cột 2: **PM (%)** - Nền màu cam, text tương ứng với giá trị
   - Cột 3: **PNAB (%)** - Nền màu tím, text tương ứng với giá trị
5. **Thống kê**
   - PM Trung bình, Tối đa
   - PNAB Trung bình, Tối đa
6. **Footer** - Thông tin cập nhật

---

## 📚 API CHÍNH

```python
from stock_report import StockReportGenerator

# Tạo generator
gen = StockReportGenerator()

# Lấy dữ liệu từ vnstock
gen.fetch_stock_data(['HPG', 'VCB', 'FPT'])

# Tính PM (Percentage Change)
pm_values = gen.calculate_pm()

# Tính PNAB (Percentage Net Aggressive Volume)
pnab_values = gen.calculate_pnab()

# Chuẩn bị dữ liệu báo cáo
report_data = gen.prepare_report_data()

# Tạo báo cáo HTML
gen.generate_html_report('my_report.html')
```

---

## 🔧 TÙY CHỈNH

### Thay Đổi Danh Sách Mã
Mở `stock_report.py` → Sửa hàm `main()`:
```python
stock_codes = ['MWG', 'REE', 'BID', 'GAS']
```

### Thay Đổi Tên File Output
```python
gen.generate_html_report('custom_name.html')
```

### Thay Đổi Màu Sắc
Mở `config.py` → Sửa `REPORT_CONFIG['colors']`

---

## 💡 VÍ DỤ NÂNG CAO

### Ví dụ 1: Báo cáo hàng ngày tự động
```python
from stock_report import StockReportGenerator
from datetime import datetime

today = datetime.now().strftime('%Y%m%d')
filename = f'stock_report_{today}.html'

gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB', 'FPT', 'VNM', 'TCB'])
gen.generate_html_report(filename)
```

### Ví dụ 2: Tạo báo cáo theo nhóm ngành
```python
groups = {
    'banks': ['VCB', 'TCB', 'BID'],
    'tech': ['FPT', 'MWG'],
}

for name, codes in groups.items():
    gen = StockReportGenerator()
    gen.fetch_stock_data(codes)
    gen.generate_html_report(f'report_{name}.html')
```

### Ví dụ 3: Phân tích thống kê
```python
gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB', 'FPT', 'VNM', 'TCB'])
report = gen.prepare_report_data()

print(f"PM Trung bình: {report['PM'].mean():.2f}%")
print(f"PNAB Trung bình: {report['PNAB'].mean():.2f}%")
print(f"PM Tối đa: {report['PM'].max():.2f}%")
print(f"PNAB Tối đa: {report['PNAB'].max():.2f}%")

gen.generate_html_report()
```

---

## ⚡ CÁCH CÀI ĐẶT LẦN ĐẦU

### 1. Kiểm tra Python
```bash
python --version
# Phải là 3.7 trở lên
```

### 2. Cài đặt thư viện
```bash
pip install -r requirements.txt
pip install git+https://github.com/thinh-vu/vnstock
```

### 3. Xác nhận cài đặt
```bash
python -c "import pandas, numpy, vnstock; print('OK')"
```

### 4. Chạy ứng dụng
```bash
python stock_report.py
```

### 5. Xem báo cáo
Mở file `stock_report.html` trong trình duyệt

---

## 🐛 KHẮC PHỤC SỰ CỐ

| Lỗi | Nguyên Nhân | Giải Pháp |
|-----|-----------|----------|
| No module named 'vnstock' | Chưa cài đặt | `pip install git+https://github.com/thinh-vu/vnstock` |
| Cannot import CafeF | API thay đổi | Tự động fallback dữ liệu mô phỏng |
| Không lấy được dữ liệu | Mạng yếu/API gặp lỗi | Chạy lại sau vài phút |
| HTML không hiển thị | Trình duyệt cũ | Dùng Chrome/Firefox/Edge |

---

## 📖 HIỂU RÕ HƠN VỀ CÔNG THỨC

### PM (Percentage Change)
**Ví dụ thực tế:**
```
Mã: HPG
- Giá mở cửa: 100,000 VND
- Giá đóng cửa: 105,000 VND
- PM = ((105,000 - 100,000) / 100,000) × 100 = +5%
```

**Ý nghĩa:**
- PM > 0: Giá tăng, nhà đầu tư lạc quan
- PM < 0: Giá giảm, nhà đầu tư bi quan
- PM = 0: Giá không đổi, thị trường trung lập

### PNAB (Percentage Net Aggressive Volume)
**Ví dụ thực tế:**
```
Mã: VCB
- Mua chủ động: 2,000,000 cổ phiếu
- Bán chủ động: 1,500,000 cổ phiếu
- PNAB = ((2,000,000 - 1,500,000) / (2,000,000 + 1,500,000)) × 100
       = (500,000 / 3,500,000) × 100
       = 14.29%
```

**Ý nghĩa:**
- PNAB > 0: Sức mua mạnh hơn sức bán
- PNAB < 0: Sức bán mạnh hơn sức mua
- PNAB = 0: Cân bằng giữa mua-bán

---

## 📞 LIÊN HỆ & HỖ TRỢ

- **vnstock:** https://github.com/thinh-vu/vnstock
- **Pandas:** https://pandas.pydata.org/
- **NumPy:** https://numpy.org/

---

## 🎓 CẤU TRÚC THÍCH HỢP CHO

✅ Sinh viên nghiên cứu chứng khoán  
✅ Nhà đầu tư cá nhân  
✅ Nhóm phân tích dữ liệu  
✅ Portfolio manager  
✅ Trading system developer  
✅ Finance analyst  

---

## ✨ ĐIỂM NỔI BẬT

- ✅ Toàn bộ mã nguồn bằng Python
- ✅ Công thức tính toán chính xác theo yêu cầu
- ✅ Báo cáo HTML thực tế và chuyên nghiệp
- ✅ Hỗ trợ tiếng Việt hoàn toàn
- ✅ Dễ dàng tùy chỉnh
- ✅ Dữ liệu từ API vnstock
- ✅ Responsive design (mobile-friendly)
- ✅ Tài liệu đầy đủ chi tiết

---

## 🎉 CHÚC MỪNG!

Bạn đã có một ứng dụng báo cáo chứng khoán hoàn chỉnh!

**Bước tiếp theo:**
1. Chạy `python stock_report.py` để tạo báo cáo đầu tiên
2. Mở `stock_report.html` để xem kết quả
3. Sửa danh sách mã nếu cần
4. Tạo báo cáo cho các mã khác

**Chúc bạn thành công! 📈**

---

**Tạo bởi:** AI Assistant  
**Cập nhật:** 28/12/2025  
**Phiên bản:** 1.0.0  
**License:** MIT
