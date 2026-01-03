import numpy as np

def top_n(df, column, n=10):
    """Top n game theo cột"""
    return df.sort_values(by=column, ascending=False).head(n)

def count_game_type(df):
    """Đếm số game Miễn phí/Trả phí"""
    counts = df['game_type'].value_counts()
    counts['Tổng số game'] = np.sum(counts.values)  # dùng numpy tính tổng
    return counts

def top_genres(df, n=10):
    """Top n thể loại"""
    genres_split = df['genres'].str.split(';', expand=True).stack()
    return genres_split.value_counts().head(n)

def top_platforms(df, n=10):
    """Top n nền tảng"""
    platforms_split = df['platforms'].str.split(';', expand=True).stack()
    return platforms_split.value_counts().head(n)

def avg_playtime_by_type(df):
    """Thời gian chơi trung bình theo loại game, dùng numpy.mean"""
    import pandas as pd
    result = df.groupby('game_type')['average_playtime'].apply(lambda x: np.mean(x))
    return result
