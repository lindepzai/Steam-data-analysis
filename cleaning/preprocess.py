import pandas as pd
import numpy as np

def clean_data(df):
    """Làm sạch & chuẩn hóa dữ liệu"""
    df = df.drop_duplicates()

    # Điền giá trị None
    df['developer'] = df['developer'].fillna('Không xác định')
    df['publisher'] = df['publisher'].fillna('Không xác định')

    numeric_cols = ['price','required_age','positive_ratings','negative_ratings',
                    'average_playtime','median_playtime','achievements']

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

    # Loại game Miễn phí / Trả phí
    df['game_type'] = df['price'].apply(lambda x: 'Miễn phí' if x==0 else 'Trả phí')

    # Loại bỏ ký tự đặc biệt trong tên
    df['name'] = df['name'].astype(str).apply(lambda x: x.encode('ascii','ignore').decode('ascii'))

    # Thêm cột tổng lượt đánh giá
    df['total_ratings'] = df['positive_ratings'] + df['negative_ratings']

    return df
