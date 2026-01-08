"""
HƯỚNG DẪN SỬ DỤNG NHANH - Stock Report Generator
"""

# ============================================================================
# 🚀 BƯỚC 1: CÀI ĐẶT LẦN ĐẦU
# ============================================================================

# Mở Terminal/PowerShell và chạy:
# cd d:\Chứng khoán\stock_report
# pip install -r requirements.txt
# pip install git+https://github.com/thinh-vu/vnstock


# ============================================================================
# 📊 BƯỚC 2: CHẠY ỨNG DỤNG
# ============================================================================

# Cách 1: Chạy với danh sách mặc định (HPG, VCB, FPT, VNM, TCB)
python stock_report.py

# Cách 2: Chạy script tương tác (nhập mã tùy chọn)
python run_report.py

# Cách 3: Sử dụng trong Python script riêng
from stock_report import StockReportGenerator

gen = StockReportGenerator()
gen.fetch_stock_data(['HPG', 'VCB'])
gen.generate_html_report('my_report.html')


# ============================================================================
# 📁 CẤU TRÚC THỪ MỤC
# ============================================================================

stock_report/
├── stock_report.py       # File chính chứa lớp StockReportGenerator
├── run_report.py         # Script tương tác
├── config.py             # Cấu hình nâng cao
├── requirements.txt      # Danh sách thư viện
├── README.md             # Hướng dẫn chi tiết
├── stock_report.html     # Báo cáo HTML (được tạo)
└── QUICKSTART.py         # File này


# ============================================================================
# 🎯 TÍNH NĂNG CHÍNH
# ============================================================================

1. PM (Percentage Change) - Cột màu CAM
   - Công thức: ((Giá đóng - Giá mở) / Giá mở) × 100%
   - Ý nghĩa: Phần trăm thay đổi giá trong ngày
   - Giá trị dương = Giá tăng
   - Giá trị âm = Giá giảm

2. PNAB (Percentage Net Aggressive Volume) - Cột màu TÍM
   - Công thức: ((Mua chủ động - Bán chủ động) / (Mua + Bán)) × 100%
   - Ý nghĩa: Tỷ lệ khối lượng giao dịch ròng
   - Giá trị dương = Sức mua vượt bán
   - Giá trị âm = Sức bán vượt mua


# ============================================================================
# 🔧 TÙY CHỈNH
# ============================================================================

# Thay đổi danh sách mã trong file stock_report.py:

def main():
    # Sửa dòng này:
    stock_codes = ['HPG', 'VCB', 'FPT', 'VNM', 'TCB']
    
    # Thành danh sách mã khác:
    stock_codes = ['MWG', 'REE', 'BID', 'GAS']


# ============================================================================
# 📊 HIỂU RÕ HƠN VỀ CÔNG THỨC
# ============================================================================

# PM (Percentage Change)
# ─────────────────────
# Ví dụ: Cổ phiếu HPG
#   - Giá mở cửa: 100,000 VND
#   - Giá đóng cửa: 105,000 VND
#   - PM = ((105,000 - 100,000) / 100,000) × 100 = +5%

# PNAB (Percentage Net Aggressive Volume)
# ────────────────────────────────────────
# Ví dụ: Cổ phiếu VCB
#   - Mua chủ động: 2,000,000 cổ phiếu
#   - Bán chủ động: 1,500,000 cổ phiếu
#   - PNAB = ((2,000,000 - 1,500,000) / (2,000,000 + 1,500,000)) × 100
#          = (500,000 / 3,500,000) × 100 = +14.29%


# ============================================================================
# 🎨 CẤU TRÚC BÁO CÁO HTML
# ============================================================================

Báo cáo bao gồm:
├── Tiêu đề (Header)
│   └── Tên báo cáo + Mô tả
├── Thanh thông tin
│   ├── Ngày tạo
│   ├── Tổng mã
│   └── Nguồn dữ liệu
├── Chú thích (Legend)
│   ├── PM - Cột màu cam
│   └── PNAB - Cột màu tím
├── Bảng dữ liệu
│   ├── Mã Chứng Khoán
│   ├── PM (%)
│   └── PNAB (%)
├── Thống kê
│   ├── PM Trung bình
│   ├── PM Tối đa
│   ├── PNAB Trung bình
│   └── PNAB Tối đa
└── Chân trang (Footer)
    └── Thông tin cập nhật


# ============================================================================
# 🐛 GỢI Ý KHẮC PHỤC SỰ CỐ
# ============================================================================

Vấn đề: "ModuleNotFoundError: No module named 'vnstock'"
Giải pháp: pip install git+https://github.com/thinh-vu/vnstock

Vấn đề: Không lấy được dữ liệu từ API
Giải pháp: 
  1. Kiểm tra kết nối internet
  2. Thử lại sau vài phút
  3. Kiểm tra xem mã chứng khoán có hợp lệ không

Vấn đề: Báo cáo HTML không hiển thị đúng
Giải pháp: 
  1. Dùng trình duyệt hiện đại (Chrome, Firefox, Edge)
  2. Kiểm tra mã hóa UTF-8


# ============================================================================
# 📚 DANH SÁCH MÃ CHỨNG KHOÁN PHỔ BIẾN
# ============================================================================

HOSE (Sàn TP. HCM):
  HPG - Hòa Phát
  VCB - Vietcombank
  FPT - FPT Software
  VNM - Vinamilk
  TCB - Techcombank
  MWG - Điện máy Xanh
  BID - BIDV
  GAS - PV Gas
  VHM - Vinhomes
  REE - REE

HNX (Sàn Hà Nội):
  HSG - Công ty CP Xây dựng Hòa Bình
  GTN - Công ty CP Gút Thành
  DHG - Dược Hậu Giang
  KLF - King Long


# ============================================================================
# 📝 GHI CHÚ
# ============================================================================

1. Dữ liệu được lấy từ vnstock API
2. Nếu API không hoạt động, ứng dụng sẽ tạo dữ liệu mô phỏng
3. Báo cáo được tạo ở định dạng HTML có thể mở bằng trình duyệt
4. Tất cả các tính toán sử dụng pandas và numpy
5. Ứng dụng hỗ trợ tiếng Việt hoàn toàn


# ============================================================================
# 📞 HỖ TRỢ THÊM
# ============================================================================

Tài liệu vnstock: https://github.com/thinh-vu/vnstock
Hướng dẫn Pandas: https://pandas.pydata.org/docs/
Hướng dẫn HTML/CSS: https://www.w3schools.com/


═══════════════════════════════════════════════════════════════════════════
                          CHÚC BẠN SỬ DỤNG VUI VẺ! 😊
═══════════════════════════════════════════════════════════════════════════
"""

if __name__ == '__main__':
    print(__doc__)
