import os
from datetime import datetime

def format_timestamp(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")

def explore_folder(path):
    if not os.path.isdir(path):
        print(f"Error: '{path}' is not a valid directory.")
        return
    
    report_lines = []
    report_lines.append(f"File Report for: {path}\n")
    report_lines.append(f"{'Filename':40} {'Size (bytes)':15} {'Created':20} {'Modified':20}\n")
    
    for filename in os.listdir(path):
        filepath = os.path.join(path, filename)
        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            created = format_timestamp(os.path.getctime(filepath))
            modified = format_timestamp(os.path.getmtime(filepath))
            report_lines.append(f"{filename:40} {size:<15} {created:20} {modified:20}")
    
    report = "\n".join(report_lines)
    print(report)
    
    # Export to file
    output_file = "file_report.txt"
    try:
        with open(output_file, "w") as f:
            f.write(report)
        print(f"\nReport saved to '{output_file}'")
    except IOError as e:
        print(f"Error writing report: {e}")

if __name__ == "__main__":
    folder = input("Enter folder path to explore: ").strip()
    explore_folder(folder)
