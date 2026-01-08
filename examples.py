"""
EXAMPLE - Ví dụ sử dụng nâng cao
Tệp này chứa các ví dụ về cách sử dụng thư viện StockReportGenerator
"""

from stock_report import StockReportGenerator
from datetime import datetime
import os


def example_1_basic():
    """
    Ví dụ 1: Sử dụng cơ bản - Tạo báo cáo với danh sách mặc định
    """
    print("\n" + "="*60)
    print("VÍ DỤ 1: Sử dụng cơ bản".center(60))
    print("="*60)
    
    # Tạo generator
    generator = StockReportGenerator()
    
    # Lấy dữ liệu
    stock_codes = ['HPG', 'VCB', 'FPT']
    generator.fetch_stock_data(stock_codes)
    
    # Tạo báo cáo
    generator.generate_html_report('example_1_basic.html')
    
    print("✓ Báo cáo được lưu tại: example_1_basic.html")


def example_2_custom_list():
    """
    Ví dụ 2: Tạo báo cáo với danh sách mã tùy chỉnh
    """
    print("\n" + "="*60)
    print("VÍ DỤ 2: Danh sách mã tùy chỉnh".center(60))
    print("="*60)
    
    generator = StockReportGenerator()
    
    # Danh sách mã tùy chỉnh
    custom_stocks = ['MWG', 'REE', 'BID', 'GAS', 'DHG']
    
    print(f"Các mã sẽ được xử lý: {', '.join(custom_stocks)}")
    
    generator.fetch_stock_data(custom_stocks)
    generator.generate_html_report('example_2_custom.html')
    
    print("✓ Báo cáo được lưu tại: example_2_custom.html")


def example_3_direct_calculation():
    """
    Ví dụ 3: Tính toán trực tiếp PM và PNAB
    """
    print("\n" + "="*60)
    print("VÍ DỤ 3: Tính toán trực tiếp".center(60))
    print("="*60)
    
    generator = StockReportGenerator()
    
    # Lấy dữ liệu
    generator.fetch_stock_data(['HPG', 'VCB'])
    
    # Tính toán PM
    pm_values = generator.calculate_pm()
    print(f"\nGiá trị PM:")
    print(pm_values)
    
    # Tính toán PNAB
    pnab_values = generator.calculate_pnab()
    print(f"\nGiá trị PNAB:")
    print(pnab_values)
    
    # Tạo báo cáo
    generator.generate_html_report('example_3_calculation.html')
    print("\n✓ Báo cáo được lưu tại: example_3_calculation.html")


def example_4_batch_reports():
    """
    Ví dụ 4: Tạo nhiều báo cáo theo từng nhóm
    """
    print("\n" + "="*60)
    print("VÍ DỤ 4: Tạo nhiều báo cáo nhóm".center(60))
    print("="*60)
    
    # Phân nhóm các cổ phiếu
    groups = {
        'banks': ['VCB', 'TCB', 'BID', 'MBB'],
        'tech': ['FPT', 'MWG', 'MSN'],
        'energy': ['GAS', 'PLX', 'BSR'],
    }
    
    for group_name, stocks in groups.items():
        print(f"\n📊 Xử lý nhóm: {group_name.upper()}")
        
        generator = StockReportGenerator()
        generator.fetch_stock_data(stocks)
        
        report_name = f'example_4_{group_name}.html'
        generator.generate_html_report(report_name)
        
        print(f"   ✓ Lưu tại: {report_name}")


def example_5_statistics():
    """
    Ví dụ 5: Lấy thống kê từ báo cáo
    """
    print("\n" + "="*60)
    print("VÍ DỤ 5: Phân tích thống kê".center(60))
    print("="*60)
    
    generator = StockReportGenerator()
    generator.fetch_stock_data(['HPG', 'VCB', 'FPT', 'VNM', 'TCB'])
    
    report_data = generator.prepare_report_data()
    
    print("\n📊 THỐNG KÊ PM:")
    print(f"  Trung bình: {report_data['PM'].mean():.2f}%")
    print(f"  Tối đa: {report_data['PM'].max():.2f}%")
    print(f"  Tối thiểu: {report_data['PM'].min():.2f}%")
    print(f"  Độ lệch chuẩn: {report_data['PM'].std():.2f}%")
    
    print("\n📊 THỐNG KÊ PNAB:")
    print(f"  Trung bình: {report_data['PNAB'].mean():.2f}%")
    print(f"  Tối đa: {report_data['PNAB'].max():.2f}%")
    print(f"  Tối thiểu: {report_data['PNAB'].min():.2f}%")
    print(f"  Độ lệch chuẩn: {report_data['PNAB'].std():.2f}%")
    
    generator.generate_html_report('example_5_statistics.html')
    print("\n✓ Báo cáo được lưu tại: example_5_statistics.html")


def example_6_daily_report():
    """
    Ví dụ 6: Tạo báo cáo hàng ngày tự động
    """
    print("\n" + "="*60)
    print("VÍ DỤ 6: Báo cáo hàng ngày".center(60))
    print("="*60)
    
    # Tạo tên file với ngày tháng
    today = datetime.now().strftime('%Y%m%d')
    filename = f'stock_report_{today}.html'
    
    print(f"Tạo báo cáo ngày hôm nay: {filename}")
    
    generator = StockReportGenerator()
    generator.fetch_stock_data(['HPG', 'VCB', 'FPT', 'VNM', 'TCB', 'MWG'])
    generator.generate_html_report(filename)
    
    print(f"✓ Báo cáo được lưu tại: {filename}")


def main():
    """
    Chạy tất cả các ví dụ
    """
    print("\n" + "="*60)
    print("DANH SÁCH CÁC VÍ DỤ".center(60))
    print("="*60)
    print("""
1. VÍ DỤ 1: Sử dụng cơ bản
2. VÍ DỤ 2: Danh sách mã tùy chỉnh
3. VÍ DỤ 3: Tính toán trực tiếp
4. VÍ DỤ 4: Tạo nhiều báo cáo nhóm
5. VÍ DỤ 5: Phân tích thống kê
6. VÍ DỤ 6: Báo cáo hàng ngày

Nhập số vị dụ (1-6, hoặc 'all' để chạy tất cả): """)
    
    choice = input(">> ").strip().lower()
    
    examples = {
        '1': example_1_basic,
        '2': example_2_custom_list,
        '3': example_3_direct_calculation,
        '4': example_4_batch_reports,
        '5': example_5_statistics,
        '6': example_6_daily_report,
    }
    
    if choice == 'all':
        for example_func in examples.values():
            try:
                example_func()
            except Exception as e:
                print(f"❌ Lỗi: {e}")
    elif choice in examples:
        try:
            examples[choice]()
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    else:
        print("❌ Lựa chọn không hợp lệ")
    
    print("\n" + "="*60)
    print("✓ Hoàn thành".center(60))
    print("="*60 + "\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Người dùng hủy bỏ")
    except Exception as e:
        print(f"\n❌ Lỗi: {e}\n")
