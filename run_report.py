"""
Script tương tác để tạo báo cáo chứng khoán với các mã tùy chọn
"""

from stock_report import StockReportGenerator
import os

def main():
    print("\n" + "="*60)
    print("🚀 CÔNG CỤ TẠO BÁO CÁO CHỨNG KHOÁN".center(60))
    print("="*60)
    
    # Lấy danh sách mã từ người dùng
    print("\n📝 Nhập danh sách mã chứng khoán (cách nhau bằng dấu phẩy)")
    print("   Ví dụ: HPG,VCB,FPT,VNM,TCB")
    print("   (Bấm Enter để dùng danh sách mặc định)\n")
    
    user_input = input(">> ").strip()
    
    if user_input:
        stock_codes = [code.strip().upper() for code in user_input.split(',')]
    else:
        stock_codes = ['HPG', 'VCB', 'FPT', 'VNM', 'TCB']
    
    # Lấy tên file output
    print("\n💾 Nhập tên file output (không cần .html)")
    print("   (Bấm Enter để dùng 'stock_report.html')\n")
    
    output_name = input(">> ").strip()
    if not output_name:
        output_name = 'stock_report'
    
    if not output_name.endswith('.html'):
        output_name += '.html'
    
    # Tạo báo cáo
    print("\n⏳ Đang tạo báo cáo...\n")
    
    generator = StockReportGenerator()
    
    if generator.fetch_stock_data(stock_codes):
        report_file = generator.generate_html_report(output_name)
        
        # Hiển thị thông tin
        print("\n" + "="*60)
        print("✅ THÀNH CÔNG!".center(60))
        print("="*60)
        print(f"\n📄 File báo cáo: {report_file}")
        print(f"📍 Vị trí: {os.path.abspath(report_file)}")
        print("\n💡 Hướng dẫn:")
        print("   1. Mở file HTML trên trong trình duyệt web")
        print("   2. Xem bảng dữ liệu với các cột PM (cam) và PNAB (tím)")
        print("   3. Kiểm tra thống kê ở dưới bảng")
        print("\n" + "="*60 + "\n")
    else:
        print("\n❌ Lỗi: Không thể tạo báo cáo\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Người dùng hủy bỏ")
    except Exception as e:
        print(f"\n❌ Lỗi: {e}\n")
