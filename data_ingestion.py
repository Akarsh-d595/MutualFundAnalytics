import pandas as pd
import os
import numpy as np
from datetime import datetime

def generate_data_quality_report(data_dir='data/raw/', report_path='reports/day1_data_quality_summary.txt'):
    print(f"Starting data ingestion and quality report generation from {data_dir}...")
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"Created directory: {data_dir}")
    if not os.path.exists('reports'):
        os.makedirs('reports')
        print("Created directory: reports")
        
    csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    if not csv_files:
        print(f"No CSV files found in {data_dir}. Please place some CSV files there.")
        with open(report_path, 'w') as f:
            f.write(f"Data Quality Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"No CSV files found in {data_dir}.\n")
        return

    overall_summary = []
    processed_files_count = 0
    total_records = 0
    total_missing_values = 0
    total_duplicate_records = 0

    with open(report_path, 'w') as report_file:
        report_file.write(f"Data Quality Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report_file.write("=" * 50 + "\n\n")

        for filename in csv_files:
            file_path = os.path.join(data_dir, filename)
            report_file.write(f"Processing File: {filename}\n")
            report_file.write("-" * 30 + "\n")
            processed_files_count += 1
            try:
                df = pd.read_csv(file_path)
                report_file.write(f"  Shape: {df.shape}\n")
                total_records += df.shape[0]
                report_file.write("  Data Types:\n")
                report_file.write(df.dtypes.to_string() + "\n")
                report_file.write("  First 5 Rows:\n")
                report_file.write(df.head().to_string() + "\n")
                
                missing_values = df.isnull().sum()
                missing_count = missing_values.sum()
                total_missing_values += missing_count
                report_file.write(f"  Missing Values Count: {missing_count}\n")
                if missing_count > 0:
                    report_file.write("    Details:\n")
                    report_file.write(missing_values[missing_values > 0].to_string() + "\n")
                
                duplicate_rows = df.duplicated().sum()
                total_duplicate_records += duplicate_rows
                report_file.write(f"  Duplicate Rows Count: {duplicate_rows}\n")
                report_file.write("\n")
                
                overall_summary.append({
                    'filename': filename,
                    'shape': df.shape,
                    'missing_values': missing_count,
                    'duplicate_rows': duplicate_rows
                })
            except Exception as e:
                report_file.write(f"  Error processing {filename}: {e}\n\n")
                print(f"Error processing {filename}: {e}")

        report_file.write("\n" + "=" * 50 + "\n")
        report_file.write("Overall Data Quality Summary\n")
        report_file.write("=" * 50 + "\n")
        report_file.write(f"Total Files Processed: {processed_files_count}\n")
        report_file.write(f"Total Records Across All Files: {total_records}\n")
        report_file.write(f"Total Missing Values Across All Files: {total_missing_values}\n")
        report_file.write(f"Total Duplicate Records Across All Files: {total_duplicate_records}\n")
        report_file.write("\nDetailed summary for each file:\n")
        for item in overall_summary:
            report_file.write(f"  - File: {item['filename']}, Shape: {item['shape']}, Missing: {item['missing_values']}, Duplicates: {item['duplicate_rows']}\n")

    print(f"Data quality report saved to: {report_path}")

if __name__ == '__main__':
    generate_data_quality_report()