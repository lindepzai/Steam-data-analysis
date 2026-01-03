import pandas as pd

def load_data(file_path):
    """Load dữ liệu CSV"""
    try:
        df = pd.read_csv(file_path)
        print(f"Dữ liệu đã được tải: {df.shape[0]} dòng, {df.shape[1]} cột")
        return df
    except FileNotFoundError:
        print("File không tồn tại!")
        return None
