# 📊 Stock Report Dashboard - Flask Web Application

Một ứng dụng web Dashboard hiện đại xây dựng bằng Flask để quản lý và theo dõi báo cáo chứng khoán với **PM (Percentage Change)** và **PNAB (Percentage Net Aggressive Volume)**.

## ✨ Tính Năng Chính

### 🎯 Dashboard Chính
- **Lấy dữ liệu real-time** - Button để fetch dữ liệu từ vnstock API
- **Chọn nhóm cổ phiếu** - Dropdown để chọn nhóm cổ phiếu được chuẩn bị sẵn
- **Nhập mã riêng** - Nhập danh sách mã cổ phiếu tùy chỉnh
- **Bảng dữ liệu động** - Hiển thị PM (cam) và PNAB (tím)
- **Biểu đồ thống kê** - Bar chart hiển thị phân bố PM và PNAB
- **Thống kê tóm tắt** - PM/PNAB Trung bình, Tối đa, Tổng mã

### ⚙️ Quản Lý Nhóm Cổ Phiếu
- **Tạo nhóm mới** - Đặt tên cho nhóm cổ phiếu
- **Thêm cổ phiếu** - Thêm mã vào nhóm
- **Xóa cổ phiếu** - Xóa mã khỏi nhóm
- **Xóa nhóm** - Xóa toàn bộ nhóm

### 📈 Metrics Chính
- **🟠 PM (Percentage Change)** - Thay đổi phần trăm giá
- **🟣 PNAB (Percentage Net Aggressive Volume)** - Khối lượng giao dịch ròng

## 🚀 Cách Chạy

### 1. Cài Đặt Dependencies
```bash
pip install -r requirements.txt
```

### 2. Chạy ứng dụng Flask
```bash
python app.py
```

### 3. Truy cập Dashboard
```
http://localhost:5000
```

## 📁 Cấu Trúc Thư Mục

```
stock_report/
├── app.py                      # Flask application chính
├── stock_report.py             # Lớp StockReportGenerator
├── requirements.txt            # Dependencies
├── templates/
│   ├── base.html              # Base template
│   ├── dashboard.html         # Trang Dashboard chính
│   └── groups.html            # Trang Quản lý Nhóm
├── static/
│   ├── css/
│   │   └── style.css          # CSS styling
│   └── js/
│       └── main.js            # JavaScript chính
└── data/
    ├── stock_groups.json      # Dữ liệu nhóm (tự tạo)
    └── report_data.json       # Dữ liệu báo cáo (tự tạo)
```

## 📖 Hướng Dẫn Sử Dụng

### Dashboard (/)

1. **Chọn Nhóm Hoặc Nhập Mã**
   - Dropdown: Chọn từ các nhóm có sẵn
   - Hoặc: Nhập danh sách mã theo dấu phẩy (VCB,HPG,FPT)

2. **Click "Lấy Dữ Liệu"**
   - Ứng dụng sẽ lấy dữ liệu từ vnstock API
   - Hiển thị loading bar trong quá trình fetch

3. **Xem Báo Cáo**
   - Bảng dữ liệu: Mã, PM (%), PNAB (%)
   - Thống kê: Trung bình, Tối đa
   - Biểu đồ: Bar chart PM & PNAB

### Quản Lý Nhóm (/groups)

1. **Tạo Nhóm Mới**
   - Nhập tên nhóm (ví dụ: "Ngân hàng")
   - Click "Tạo Nhóm"

2. **Thêm Cổ Phiếu Vào Nhóm**
   - Nhập mã cổ phiếu
   - Click "Thêm"

3. **Xóa Cổ Phiếu Khỏi Nhóm**
   - Click nút ✕ bên cạnh mã

4. **Xóa Nhóm**
   - Click nút 🗑️ Xóa

## 🔌 API Endpoints

### GET /api/groups
Lấy danh sách tất cả nhóm
```json
{
  "success": true,
  "groups": {
    "Ngân hàng": ["VCB", "TCB", "BID"],
    "Công nghệ": ["FPT", "MWG"]
  }
}
```

### POST /api/groups
Tạo nhóm mới
```json
{
  "name": "Tên nhóm mới"
}
```

### DELETE /api/groups/<group_name>
Xóa nhóm

### POST /api/groups/<group_name>/stocks
Thêm cổ phiếu vào nhóm
```json
{
  "stock": "HPG"
}
```

### DELETE /api/groups/<group_name>/stocks/<stock>
Xóa cổ phiếu khỏi nhóm

### POST /api/fetch-data
Lấy dữ liệu chứng khoán
```json
{
  "stocks": ["HPG", "VCB", "FPT"]
}
```

Response:
```json
{
  "success": true,
  "data": [
    {"Mã": "HPG", "PM": 2.50, "PNAB": 15.30},
    {"Mã": "VCB", "PM": -1.20, "PNAB": -8.50}
  ],
  "stats": {
    "pm_mean": 1.15,
    "pm_max": 2.50,
    "pm_min": -1.20,
    "pnab_mean": 3.40,
    "pnab_max": 15.30,
    "pnab_min": -8.50,
    "total_stocks": 2
  },
  "timestamp": "2025-12-28 14:30:45"
}
```

### GET /api/report
Lấy dữ liệu báo cáo hiện tại

## 🎨 Giao Diện

### Thiết Kế
- **Responsive Design** - Hoạt động trên desktop, tablet, mobile
- **Modern UI** - Gradient, smooth animations
- **Dark/Light Mode Ready** - CSS variables cho theme
- **Accessible** - WCAG compliant

### Màu Sắc
- 🟠 **Cam** - PM (Percentage Change)
- 🟣 **Tím** - PNAB (Percentage Net Aggressive Volume)
- 🟢 **Xanh** - Giá trị dương
- 🔴 **Đỏ** - Giá trị âm

## 💻 Công Nghệ

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Chart**: Chart.js
- **Data**: JSON (file-based)
- **API**: vnstock

## 📊 Ví Dụ Danh Sách Nhóm Mặc Định

```json
{
  "Ngân hàng": ["VCB", "TCB", "BID", "MBB", "STB"],
  "Công nghệ": ["FPT", "MWG", "MSN", "CTD"],
  "Năng lượng": ["GAS", "REE", "PLX", "BSR"],
  "Bất động sản": ["VHM", "PDR", "VRE"],
  "Tiêu dùng": ["VNM", "SAB", "PNJ", "PPC"]
}
```

## 🔧 Tùy Chỉnh

### Thêm Nhóm Mặc Định Mới
Mở `app.py` → Sửa `DEFAULT_GROUPS`

### Thay Đổi Port
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Port 5001
```

### Bật/Tắt Debug Mode
```python
app.run(debug=False)  # Production
```

## 📝 Công Thức

### PM (Percentage Change)
```
PM = ((Giá đóng cửa - Giá mở cửa) / Giá mở cửa) × 100%
```

### PNAB (Percentage Net Aggressive Volume)
```
PNAB = ((Mua chủ động - Bán chủ động) / (Mua chủ động + Bán chủ động)) × 100%
```

## 🐛 Troubleshooting

### Lỗi: "Port already in use"
```bash
# Thay đổi port trong app.py
app.run(port=5001)
```

### Lỗi: "No module named 'flask'"
```bash
pip install Flask
```

### Lỗi: "vnstock module not found"
```bash
pip install git+https://github.com/thinh-vu/vnstock
```

### Không lấy được dữ liệu
1. Kiểm tra kết nối internet
2. Kiểm tra mã cổ phiếu có hợp lệ
3. Đợi vài giây rồi thử lại

## 📞 Liên Hệ & Hỗ Trợ

- vnstock: https://github.com/thinh-vu/vnstock
- Flask: https://flask.palletsprojects.com/
- Chart.js: https://www.chartjs.org/

## 📄 License

MIT License

---

**Tạo bởi:** AI Assistant  
**Ngày:** 28/12/2025  
**Phiên bản:** 1.0.0  
**Status:** Production Ready ✅
