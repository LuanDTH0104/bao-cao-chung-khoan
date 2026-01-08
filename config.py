"""
Advanced Configuration - Cấu hình nâng cao cho ứng dụng báo cáo chứng khoán
"""

# Danh sách các mã chứng khoán phổ biến trên HOSE
HOSE_STOCKS = {
    'HPG': 'Hòa Phát',
    'VCB': 'Vietcombank',
    'FPT': 'FPT Software',
    'VNM': 'Vinamilk',
    'TCB': 'Techcombank',
    'MWG': 'Điện máy Xanh',
    'BID': 'BIDV',
    'GAS': 'PV Gas',
    'VHM': 'Vinhomes',
    'REE': 'REE',
    'MSN': 'Masteel',
    'SAB': 'Sabeco',
    'SBT': 'Sacombank',
    'STB': 'Sacombank',
    'PNJ': 'PNJ',
    'MBB': 'MB Bank',
    'CTG': 'Petrolimex',
}

# Danh sách các mã chứng khoán phổ biến trên HNX
HNX_STOCKS = {
    'HSG': 'Hoà Bình',
    'GTN': 'Gút Thành',
    'DHG': 'Dược Hậu Giang',
    'KLF': 'King Long',
    'DRC': 'Chứng chỉ Dầu thô',
}

# Cấu hình báo cáo
REPORT_CONFIG = {
    'title': '📊 Báo Cáo Chứng Khoán',
    'subtitle': 'Phân tích dữ liệu thị trường PM & PNAB',
    'colors': {
        'pm': '#ff8c00',           # Màu cam cho PM
        'pm_bg': 'rgba(255, 165, 0, 0.1)',
        'pnab': '#800080',         # Màu tím cho PNAB
        'pnab_bg': 'rgba(128, 0, 128, 0.1)',
        'positive': '#27ae60',     # Xanh cho giá trị dương
        'negative': '#e74c3c',     # Đỏ cho giá trị âm
        'primary': '#667eea',
        'secondary': '#764ba2',
    },
    'theme': {
        'font_family': "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
        'border_radius': '10px',
        'shadow': '0 10px 40px rgba(0, 0, 0, 0.2)',
    }
}

# Các công thức tính toán
FORMULAS = {
    'PM': {
        'name': 'Thay đổi phần trăm',
        'formula': 'PM = ((Giá đóng cửa - Giá mở cửa) / Giá mở cửa) × 100%',
        'color': 'orange',
        'meaning': '''
        PM (Percentage Change) cho biết mức thay đổi giá trong ngày:
        - PM > 0: Giá tăng, sự lạc quan của thị trường
        - PM < 0: Giá giảm, sự bi quan của thị trường
        - PM = 0: Giá không thay đổi, thị trường trung lập
        '''
    },
    'PNAB': {
        'name': 'Khối lượng giao dịch ròng',
        'formula': 'PNAB = ((Mua chủ động - Bán Chủ Động) / (Mua Chủ động + Bán Chủ Động)) × 100%',
        'color': 'purple',
        'meaning': '''
        PNAB (Percentage Net Aggressive Volume) cho biết cơ cấu khối lượng giao dịch:
        - PNAB > 0: Khối lượng mua vượt bán, sức mua mạnh
        - PNAB < 0: Khối lượng bán vượt mua, sức bán mạnh
        - PNAB = 0: Cân bằng giữa mua-bán, trung lập
        '''
    }
}

# Cấu hình export
EXPORT_CONFIG = {
    'default_filename': 'stock_report.html',
    'timestamp_format': '%d/%m/%Y %H:%M:%S',
    'decimal_places': 2,
    'include_stats': True,
    'include_legend': True,
}

# Thống kê metrics
STATS_METRICS = ['PM', 'PNAB']

# Danh sách các exchange
EXCHANGES = {
    'HOSE': 'Sàn giao dịch chứng khoán Thành phố Hồ Chí Minh',
    'HNX': 'Sàn giao dịch chứng khoán Hà Nội',
    'UPCOM': 'Sàn Chứng chỉ chứa ngoài sàn',
}

print("✓ Cấu hình nâng cao được tải thành công")
if __name__ == '__main__':
    print("\n" + "="*60)
    print("DANH SÁCH CHỨNG KHOÁN HOSE")
    print("="*60)
    for code, name in sorted(HOSE_STOCKS.items()):
        print(f"{code:6} - {name}")
    
    print("\n" + "="*60)
    print("DANH SÁCH CHỨNG KHOÁN HNX")
    print("="*60)
    for code, name in sorted(HNX_STOCKS.items()):
        print(f"{code:6} - {name}")
    
    print("\n" + "="*60)
    print("CÔNG THỨC TÍNH TOÁN")
    print("="*60)
    for metric, info in FORMULAS.items():
        print(f"\n{metric}: {info['name']}")
        print(f"  Công thức: {info['formula']}")
        print(f"  Màu sắc: {info['color']}")
