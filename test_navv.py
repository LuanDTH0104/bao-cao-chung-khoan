#!/usr/bin/env python3
"""Quick test to verify NAVV calculation"""

from stock_report import StockReportGenerator

# Test NAVV calculation
sg = StockReportGenerator()
sg.fetch_stock_data(['HPG', 'VCB', 'FPT'])
sg.calculate_pm()
sg.calculate_pnab()
sg.calculate_navv()

print("✅ NAVV Calculation Test Results:")
print("=" * 60)

# Display sample data
result_df = sg.df.groupby('Mã').first().reset_index()[['Mã', 'PM', 'PNAB', 'NAVV']]
print(result_df.to_string(index=False))

print("\n✅ NAVV metrics added successfully!")
print(f"\nNAVV Sample Values:")
for _, row in result_df.iterrows():
    print(f"  {row['Mã']:5s}: {row['NAVV']:15.0f} ({row['NAVV']/1000000:8.2f}M)")
