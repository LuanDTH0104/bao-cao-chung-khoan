# 📊 Stock Report Generator - Báo Cáo Chứng Khoán

Ứng dụng Python tạo báo cáo chứng khoán từ dữ liệu vnstock với các metrics PM (Percentage Change) và PNAB (Percentage Net Aggressive Volume).

**Ngôn ngữ:** Python 3.7+  
**Định dạng output:** HTML (Interactive Report)  
**Nguồn dữ liệu:** vnstock API

---

## 🎯 Tính Năng Chính

### 📈 PM (Percentage Change) - Thay đổi phần trăm **[Cột màu CAM]**

```
Công thức: PM = ((Giá đóng cửa - Giá mở cửa) / Giá mở cửa) × 100%
```

**Ý nghĩa:**
- **PM > 0:** Giá tăng trong ngày → Sự lạc quan của thị trường
- **PM < 0:** Giá giảm trong ngày → Sự bi quan của thị trường  
- **PM = 0:** Giá không thay đổi → Thị trường trung lập

**Ví dụ:**
```
Mã: HPG
- Giá mở cửa: 100,000 VND
- Giá đóng cửa: 105,000 VND
- PM = ((105,000 - 100,000) / 100,000) × 100 = +5% ✓
```

---

### 💜 PNAB (Percentage Net Aggressive Volume) - Khối lượng giao dịch ròng **[Cột màu TÍM]**

```
Công thức: PNAB = ((Mua chủ động - Bán Chủ Động) / (Mua Chủ động + Bán Chủ Động)) × 100%
```

**Ý nghĩa:**
- **PNAB > 0:** Khối lượng mua vượt bán → Sức mua mạnh
- **PNAB < 0:** Khối lượng bán vượt mua → Sức bán mạnh
- **PNAB = 0:** Cân bằng mua-bán → Trung lập

**Ví dụ:**
```
Mã: VCB
- Mua chủ động: 2,000,000 cổ phiếu
- Bán chủ động: 1,500,000 cổ phiếu
- PNAB = ((2,000,000 - 1,500,000) / 3,500,000) × 100 = +14.29% ✓
```

---

## 📋 Yêu Cầu Hệ Thống

- **Python:** 3.7 trở lên
- **OS:** Windows, macOS, Linux
- **Kết nối:** Internet (để lấy dữ liệu từ vnstock API)

---

## 🚀 Cài Đặt

### 1. Clone hoặc tải dự án

```bash
cd stock_report
```

### 2. Cài đặt các thư viện phụ thuộc

```bash
pip install -r requirements.txt
pip install git+https://github.com/thinh-vu/vnstock
```

### 3. Xác nhận cài đặt

```bash
python -c "import vnstock, pandas, numpy; print('✓ Cài đặt thành công')"
```

---

## 📖 Hướng Dẫn Sử Dụng

### Cách 1: Chạy với danh sách mặc định

```bash
python stock_report.py
```

Sẽ tạo báo cáo cho: `HPG, VCB, FPT, VNM, TCB`

### Cách 2: Script tương tác (nhập mã tùy chỉnh)

```bash
python run_report.py
```

Nhập danh sách mã chứng khoán theo dấu phẩy:
```
>> HPG,MWG,REE,BID
```

### Cách 3: Sử dụng trong Python script

```python
from stock_report import StockReportGenerator

# Tạo generator
gen = StockReportGenerator()

# Lấy dữ liệu
gen.fetch_stock_data(['HPG', 'VCB', 'FPT'])

# Tạo báo cáo HTML
gen.generate_html_report('my_report.html')

# Xem báo cáo bằng trình duyệt
import webbrowser
webbrowser.open('my_report.html')
```

### Cách 4: Xem các ví dụ nâng cao

```bash
python examples.py
```

---

## 📁 Cấu Trúc Dự Án

```
stock_report/
├── stock_report.py       # File chính - Lớp StockReportGenerator
├── run_report.py         # Script tương tác
├── config.py             # Cấu hình nâng cao (danh sách mã, màu sắc)
├── examples.py           # Các ví dụ sử dụng
├── QUICKSTART.py         # Hướng dẫn nhanh
├── requirements.txt      # Danh sách thư viện
├── README.md             # Tài liệu này
└── stock_report.html     # Báo cáo HTML (được tạo tự động)
```

---

## 🎨 Giao Diện Báo Cáo HTML

### Các thành phần chính:

1. **Header** - Tiêu đề báo cáo
2. **Info Bar** - Ngày tạo, tổng mã, nguồn dữ liệu
3. **Legend** - Chú thích các cột
4. **Bảng dữ liệu**
   - Mã Chứng Khoán
   - **PM (%)** - Cột màu **cam**
   - **PNAB (%)** - Cột màu **tím**
5. **Thống kê tóm tắt** - PM & PNAB trung bình/tối đa
6. **Footer** - Thông tin cập nhật

### Màu sắc:
- 🟠 **Cam** - PM (Percentage Change)
- 🟣 **Tím** - PNAB (Percentage Net Aggressive Volume)
- 🟢 **Xanh** - Giá trị dương (+)
- 🔴 **Đỏ** - Giá trị âm (-)

---

## 📚 Danh Sách Mã Chứng Khoán Phổ Biến

### HOSE (Sàn giao dịch TP. Hồ Chí Minh)

| Mã   | Công ty               | Lĩnh vực   |
|------|----------------------|-----------|
| HPG  | Hòa Phát             | Thép      |
| VCB  | Vietcombank          | Ngân hàng |
| FPT  | FPT Software         | CNTT      |
| VNM  | Vinamilk             | F&B       |
| TCB  | Techcombank          | Ngân hàng |
| MWG  | Điện máy Xanh        | Bán lẻ    |
| BID  | BIDV                 | Ngân hàng |
| GAS  | PV Gas               | Năng lượng|
| VHM  | Vinhomes             | Bất động sản|
| REE  | Công ty REE          | Năng lượng|

### HNX (Sàn giao dịch Hà Nội)

| Mã   | Công ty               | Lĩnh vực   |
|------|----------------------|-----------|
| HSG  | Công ty Xây dựng Hòa Bình | Xây dựng |
| DHG  | Dược Hậu Giang       | Dược phẩm |
| GTN  | Gút Thành            | Thương mại|

---

## 🔧 Tùy Chỉnh Nâng Cao

### Thay đổi danh sách mã chứng khoán

Mở `stock_report.py` và sửa hàm `main()`:

```python
def main():
    # Thay đổi danh sách này:
    stock_codes = ['HPG', 'VCB', 'FPT', 'VNM', 'TCB']
    
    # Thành:
    stock_codes = ['MWG', 'REE', 'BID', 'GAS']
    
    # ...
```

### Thay đổi tên file output

```python
generator.generate_html_report('my_custom_report.html')
```

### Sửa cấu hình màu sắc

Mở `config.py` và sửa phần `REPORT_CONFIG`:

```python
REPORT_CONFIG = {
    'colors': {
        'pm': '#ff8c00',           # Màu cam
        'pnab': '#800080',         # Màu tím
        'positive': '#27ae60',     # Xanh
        'negative': '#e74c3c',     # Đỏ
    }
}
```

---

## 💻 API Reference

### Class: `StockReportGenerator`

#### Phương thức chính:

```python
gen = StockReportGenerator()
```

**1. Lấy dữ liệu:**
```python
gen.fetch_stock_data(stock_codes, start_date=None, end_date=None)
# stock_codes: List[str] - Danh sách mã
# start_date: str - Ngày bắt đầu (YYYY-MM-DD)
# end_date: str - Ngày kết thúc (YYYY-MM-DD)
# Returns: bool - True nếu thành công
```

**2. Tính PM:**
```python
pm_values = gen.calculate_pm()
# Returns: pandas.Series - Giá trị PM
```

**3. Tính PNAB:**
```python
pnab_values = gen.calculate_pnab()
# Returns: pandas.Series - Giá trị PNAB
```

**4. Chuẩn bị dữ liệu báo cáo:**
```python
report_data = gen.prepare_report_data()
# Returns: pandas.DataFrame - DataFrame chứa PM & PNAB
```

**5. Tạo báo cáo HTML:**
```python
gen.generate_html_report(output_file='stock_report.html')
# output_file: str - Tên file output
# Returns: str - Đường dẫn file
```

---

## 🐛 Troubleshooting

### ❌ Lỗi: "No module named 'vnstock'"

**Giải pháp:**
```bash
pip install git+https://github.com/thinh-vu/vnstock
```

### ❌ Lỗi: "Cannot import name 'CafeF'"

**Giải pháp:** 
Ứng dụng sẽ tự động tạo dữ liệu mô phỏng. Đây là hành vi bình thường.

### ❌ Lỗi: "Không lấy được dữ liệu"

**Nguyên nhân & Giải pháp:**
1. **Kiểm tra kết nối internet** - Tắt/bật WiFi
2. **Thử lại sau vài phút** - API có thể bị quá tải
3. **Kiểm tra mã chứng khoán** - Đảm bảo mã là chính xác
4. **Xem log lỗi** - Tìm chi tiết lỗi trong output

### ❌ Lỗi: Báo cáo HTML không hiển thị đúng

**Giải pháp:**
1. Dùng trình duyệt hiện đại (Chrome, Firefox, Edge)
2. Chuột phải → Reload hoặc Ctrl+F5
3. Kiểm tra encoding UTF-8

---

## 📊 Ví Dụ Sử Dụng

### Ví dụ 1: Báo cáo cơ bản

```python
from stock_report import StockReportGenerator

gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB', 'FPT'])
gen.generate_html_report('basic_report.html')
```

### Ví dụ 2: Báo cáo theo nhóm ngành

```python
from stock_report import StockReportGenerator

groups = {
    'banks': ['VCB', 'TCB', 'BID'],
    'tech': ['FPT', 'MWG'],
    'energy': ['GAS', 'REE'],
}

for group_name, stocks in groups.items():
    gen = StockReportGenerator()
    gen.fetch_stock_data(stocks)
    gen.generate_html_report(f'report_{group_name}.html')
```

### Ví dụ 3: Phân tích thống kê

```python
from stock_report import StockReportGenerator

gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB', 'FPT', 'VNM', 'TCB'])
report = gen.prepare_report_data()

print(f"PM Trung bình: {report['PM'].mean():.2f}%")
print(f"PNAB Trung bình: {report['PNAB'].mean():.2f}%")

gen.generate_html_report('analysis_report.html')
```

---

## 📞 Hỗ Trợ & Tài Liệu

- **vnstock Documentation:** https://github.com/thinh-vu/vnstock
- **Pandas Documentation:** https://pandas.pydata.org/docs/
- **NumPy Documentation:** https://numpy.org/doc/
- **HTML/CSS Tutorials:** https://www.w3schools.com/

---

## 📝 Notes

1. **Dữ liệu:** Được lấy từ vnstock API thông qua nguồn công khai
2. **Fallback:** Nếu API không hoạt động, ứng dụng tạo dữ liệu mô phỏng để test
3. **Tính toán:** Sử dụng pandas và numpy cho hiệu suất cao
4. **Hỗ trợ:** Tiếng Việt hoàn toàn (UTF-8)
5. **License:** MIT

---

## 🎓 Học Thêm

### Công thức PM

```
PM cho biết cổ phiếu tăng hay giảm trong ngày.
- Nếu PM > 0: Nhà đầu tư lạc quan, giá đi lên
- Nếu PM < 0: Nhà đầu tư bi quan, giá đi xuống
- Sử dụng để nhận diện xu hướng ngắn hạn
```

### Công thức PNAB

```
PNAB cho biết "nhân tố" nào (mua hay bán) mạnh hơn.
- Nếu PNAB > 0: Sức mua > Sức bán → Có thể tăng tiếp
- Nếu PNAB < 0: Sức bán > Sức mua → Có thể giảm tiếp
- Sử dụng để xác nhận xu hướng
```

---

## 🎉 Chúc Bạn Sử Dụng Vui Vẻ!

Nếu bạn có câu hỏi hoặc đề xuất, vui lòng liên hệ.

**Tạo bởi:** AI Assistant  
**Cập nhật:** 28/12/2025  
**Phiên bản:** 1.0.0

