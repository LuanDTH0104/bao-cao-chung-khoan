"""
Stock Report Dashboard - Flask Application
Ứng dụng web Dashboard để quản lý và xem báo cáo chứng khoán
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json
import os
from pathlib import Path
from stock_report import StockReportGenerator
import pandas as pd
import numpy as np

# Khởi tạo Flask app
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
app.config['SECRET_KEY'] = 'stock-report-secret-key'

# Đường dẫn dữ liệu
DATA_DIR = Path('data')
GROUPS_FILE = DATA_DIR / 'stock_groups.json'
REPORT_FILE = DATA_DIR / 'report_data.json'

# Tạo thư mục nếu chưa có
DATA_DIR.mkdir(exist_ok=True)

# Khởi tạo file groups nếu chưa có
DEFAULT_GROUPS = {
    "Ngân hàng": ["VCB", "TCB", "BID", "MBB", "STB"],
    "Công nghệ": ["FPT", "MWG", "MSN", "CTD"],
    "Năng lượng": ["GAS", "REE", "PLX", "BSR"],
    "Bất động sản": ["VHM", "PDR", "VRE"],
    "Tiêu dùng": ["VNM", "SAB", "PNJ", "PPC"]
}


def load_groups():
    """Tải danh sách nhóm từ file"""
    if GROUPS_FILE.exists():
        try:
            with open(GROUPS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return DEFAULT_GROUPS
    return DEFAULT_GROUPS


def save_groups(groups):
    """Lưu danh sách nhóm vào file"""
    with open(GROUPS_FILE, 'w', encoding='utf-8') as f:
        json.dump(groups, f, ensure_ascii=False, indent=2)


def load_report():
    """Tải dữ liệu báo cáo từ file"""
    if REPORT_FILE.exists():
        try:
            with open(REPORT_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return None
    return None


def save_report(report_data):
    """Lưu dữ liệu báo cáo vào file"""
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, ensure_ascii=False, indent=2)


# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Trang chủ - Dashboard chính"""
    groups = load_groups()
    report_data = load_report()
    return render_template('dashboard.html', 
                         groups=groups, 
                         report_data=report_data)


@app.route('/groups')
def groups_page():
    """Trang quản lý nhóm cổ phiếu"""
    groups = load_groups()
    return render_template('groups.html', groups=groups)


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/api/fetch-data', methods=['POST'])
def fetch_data():
    """
    API endpoint để lấy dữ liệu chứng khoán
    POST data: { "stocks": ["HPG", "VCB", ...] }
    """
    try:
        data = request.get_json()
        stocks = data.get('stocks', [])
        
        if not stocks:
            return jsonify({
                'success': False,
                'message': 'Vui lòng chọn ít nhất một cổ phiếu'
            }), 400
        
        print(f"📊 Đang lấy dữ liệu cho {len(stocks)} mã...")
        
        # Tạo generator
        generator = StockReportGenerator()
        
        # Lấy dữ liệu
        if not generator.fetch_stock_data(stocks):
            return jsonify({
                'success': False,
                'message': 'Lỗi: Không thể lấy dữ liệu từ API'
            }), 500
        
        # Chuẩn bị dữ liệu
        report_data = generator.prepare_report_data()
        
        # Chuyển đổi sang dictionary
        report_dict = report_data.to_dict('records')
        
        # Tính thống kê
        stats = {
            'pm_mean': float(report_data['PM'].mean()),
            'pm_max': float(report_data['PM'].max()),
            'pm_min': float(report_data['PM'].min()),
            'pnab_mean': float(report_data['PNAB'].mean()),
            'pnab_max': float(report_data['PNAB'].max()),
            'pnab_min': float(report_data['PNAB'].min()),
            'total_stocks': len(report_data)
        }
        
        # Tạo response
        response_data = {
            'success': True,
            'data': report_dict,
            'stats': stats,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Lưu báo cáo
        save_report(response_data)
        
        print(f"✓ Lấy dữ liệu thành công: {len(report_dict)} mã")
        
        return jsonify(response_data)
    
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return jsonify({
            'success': False,
            'message': f'Lỗi: {str(e)}'
        }), 500


@app.route('/api/groups', methods=['GET'])
def get_groups():
    """Lấy danh sách nhóm"""
    groups = load_groups()
    return jsonify({'success': True, 'groups': groups})


@app.route('/api/groups', methods=['POST'])
def create_group():
    """Tạo nhóm cổ phiếu mới"""
    try:
        data = request.get_json()
        group_name = data.get('name', '').strip()
        
        if not group_name:
            return jsonify({
                'success': False,
                'message': 'Tên nhóm không được để trống'
            }), 400
        
        groups = load_groups()
        
        if group_name in groups:
            return jsonify({
                'success': False,
                'message': f'Nhóm "{group_name}" đã tồn tại'
            }), 400
        
        groups[group_name] = []
        save_groups(groups)
        
        return jsonify({
            'success': True,
            'message': f'Tạo nhóm "{group_name}" thành công',
            'groups': groups
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/groups/<group_name>', methods=['DELETE'])
def delete_group(group_name):
    """Xóa nhóm cổ phiếu"""
    try:
        groups = load_groups()
        
        if group_name not in groups:
            return jsonify({
                'success': False,
                'message': f'Nhóm "{group_name}" không tồn tại'
            }), 404
        
        del groups[group_name]
        save_groups(groups)
        
        return jsonify({
            'success': True,
            'message': f'Xóa nhóm "{group_name}" thành công',
            'groups': groups
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/groups/<group_name>/stocks', methods=['POST'])
def add_stock_to_group(group_name):
    """Thêm cổ phiếu vào nhóm"""
    try:
        data = request.get_json()
        stock = data.get('stock', '').strip().upper()
        
        if not stock:
            return jsonify({
                'success': False,
                'message': 'Mã cổ phiếu không được để trống'
            }), 400
        
        groups = load_groups()
        
        if group_name not in groups:
            return jsonify({
                'success': False,
                'message': f'Nhóm "{group_name}" không tồn tại'
            }), 404
        
        if stock in groups[group_name]:
            return jsonify({
                'success': False,
                'message': f'Mã "{stock}" đã có trong nhóm'
            }), 400
        
        groups[group_name].append(stock)
        save_groups(groups)
        
        return jsonify({
            'success': True,
            'message': f'Thêm "{stock}" vào nhóm "{group_name}" thành công',
            'groups': groups
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/groups/<group_name>/stocks/<stock>', methods=['DELETE'])
def remove_stock_from_group(group_name, stock):
    """Xóa cổ phiếu khỏi nhóm"""
    try:
        stock = stock.upper()
        groups = load_groups()
        
        if group_name not in groups:
            return jsonify({
                'success': False,
                'message': f'Nhóm "{group_name}" không tồn tại'
            }), 404
        
        if stock not in groups[group_name]:
            return jsonify({
                'success': False,
                'message': f'Mã "{stock}" không có trong nhóm'
            }), 404
        
        groups[group_name].remove(stock)
        save_groups(groups)
        
        return jsonify({
            'success': True,
            'message': f'Xóa "{stock}" khỏi nhóm "{group_name}" thành công',
            'groups': groups
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/report', methods=['GET'])
def get_report():
    """Lấy dữ liệu báo cáo hiện tại"""
    report_data = load_report()
    if report_data:
        return jsonify(report_data)
    return jsonify({'success': False, 'message': 'Chưa có dữ liệu báo cáo'}), 404


@app.route('/api/fetch-all-groups', methods=['POST'])
def fetch_all_groups():
    """
    Lấy dữ liệu cho tất cả nhóm cổ phiếu
    """
    try:
        groups = load_groups()
        
        all_reports = {}
        
        for group_name, stocks in groups.items():
            if not stocks:
                continue
            
            print(f"📊 Đang lấy dữ liệu cho nhóm: {group_name}")
            
            generator = StockReportGenerator()
            
            if not generator.fetch_stock_data(stocks):
                all_reports[group_name] = {
                    'success': False,
                    'message': f'Không thể lấy dữ liệu cho nhóm {group_name}'
                }
                continue
            
            report_data = generator.prepare_report_data()
            
            # Chuyển đổi sang dictionary
            report_dict = report_data.to_dict('records')
            
            # Tính thống kê
            stats = {
                'pm_mean': float(report_data['PM'].mean()),
                'pm_max': float(report_data['PM'].max()),
                'pm_min': float(report_data['PM'].min()),
                'pnab_mean': float(report_data['PNAB'].mean()),
                'pnab_max': float(report_data['PNAB'].max()),
                'pnab_min': float(report_data['PNAB'].min()),
                'total_stocks': len(report_data)
            }
            
            all_reports[group_name] = {
                'success': True,
                'data': report_dict,
                'stats': stats,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        
        return jsonify({
            'success': True,
            'groups': all_reports,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return jsonify({
            'success': False,
            'message': f'Lỗi: {str(e)}'
        }), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Xử lý lỗi 404"""
    return jsonify({'success': False, 'message': 'Không tìm thấy'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Xử lý lỗi 500"""
    return jsonify({'success': False, 'message': 'Lỗi server'}), 500


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 STOCK REPORT DASHBOARD - FLASK APP")
    print("="*60)
    print("\n📱 Truy cập: http://localhost:5000")
    print("📊 Dashboard: http://localhost:5000/")
    print("⚙️  Quản lý nhóm: http://localhost:5000/groups")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
