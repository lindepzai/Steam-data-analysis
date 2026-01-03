import tkinter as tk
from tkinter import filedialog, messagebox
import matplotlib

from utils.loader import load_data
from cleaning.preprocess import clean_data
from analysis.stats import top_n, count_game_type, top_genres, top_platforms, avg_playtime_by_type
from visualization.plots import plot_bar

# Hiển thị tiếng Việt
matplotlib.rcParams['font.family'] = 'Tahoma'
matplotlib.rcParams['axes.unicode_minus'] = False

class SteamApp:
    def __init__(self, master):
        self.master = master
        master.title("Phân tích dữ liệu Steam Game")
        master.geometry("700x600")

        tk.Label(master, text="Chọn file CSV Steam", font=("Arial", 12)).pack(pady=10)
        tk.Button(master, text="Chọn file CSV", width=35, command=self.load_file).pack(pady=5)
        tk.Button(master, text="Top 10 game tích cực", width=35, command=self.show_top10_pos).pack(pady=5)
        tk.Button(master, text="Top 10 game tiêu cực", width=35, command=self.show_top10_neg).pack(pady=5)
        tk.Button(master, text="Phân bố Miễn phí/Trả phí", width=35, command=self.show_game_type).pack(pady=5)
        tk.Button(master, text="Top 10 thể loại", width=35, command=self.show_top10_genres).pack(pady=5)
        tk.Button(master, text="Top 10 nền tảng", width=35, command=self.show_top10_platforms).pack(pady=5)
        tk.Button(master, text="Thời gian chơi trung bình Miễn phí/Trả phí", width=35, command=self.show_avg_playtime_type).pack(pady=5)
        tk.Button(master, text="Xuất toàn bộ dữ liệu đã clean", width=35, command=self.export_all).pack(pady=5)
        tk.Button(master, text="Xuất tất cả biểu đồ", width=35, command=self.plot_all_charts).pack(pady=5)

        self.df = None

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files","*.csv")])
        if file_path:
            self.df = load_data(file_path)
            if self.df is not None:
                self.df = clean_data(self.df)
                messagebox.showinfo("Thông báo", f"Dữ liệu đã được load và làm sạch!\nTổng {self.df.shape[0]} dòng, {self.df.shape[1]} cột")

    def show_top10_pos(self):
        if self.df is not None:
            top10 = top_n(self.df, 'positive_ratings', 10)
            print(top10[['name','positive_ratings']])
            plot_bar(top10['name'], top10['positive_ratings'],
                     title="Top 10 trò chơi tích cực nhất", xlabel="Tên game", ylabel="Lượt đánh giá")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def show_top10_neg(self):
        if self.df is not None:
            top10 = top_n(self.df, 'negative_ratings', 10)
            print(top10[['name','negative_ratings']])
            plot_bar(top10['name'], top10['negative_ratings'],
                     title="Top 10 trò chơi tiêu cực nhất", xlabel="Tên game", ylabel="Lượt đánh giá")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def show_game_type(self):
        if self.df is not None:
            counts = count_game_type(self.df)
            print(counts)
            plot_bar(counts.index, counts.values,
                     title="Phân bố Miễn phí vs Trả phí", xlabel="Loại game", ylabel="Số lượng", rotate_x=0)
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def show_top10_genres(self):
        if self.df is not None:
            top10 = top_genres(self.df, 10)
            print(top10)
            plot_bar(top10.index, top10.values,
                     title="Top 10 thể loại game phổ biến", xlabel="Thể loại", ylabel="Số lượng")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def show_top10_platforms(self):
        if self.df is not None:
            top10 = top_platforms(self.df, 10)
            print(top10)
            plot_bar(top10.index, top10.values,
                     title="Top 10 nền tảng phổ biến", xlabel="Nền tảng", ylabel="Số lượng")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def show_avg_playtime_type(self):
        if self.df is not None:
            avg_time = avg_playtime_by_type(self.df)
            print(avg_time)
            plot_bar(avg_time.index, avg_time.values,
                     title="Thời gian chơi trung bình: Miễn phí vs Trả phí",
                     xlabel="Loại game", ylabel="Thời gian chơi trung bình (phút)")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def export_all(self):
        """Xuất tất cả dữ liệu đã clean"""
        if self.df is not None:
            print(self.df)
            messagebox.showinfo("Thông báo", f"Đã xuất toàn bộ dữ liệu vào console.\nTổng {self.df.shape[0]} dòng")
        else:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")

    def plot_all_charts(self):
        """Vẽ tất cả biểu đồ cùng lúc"""
        if self.df is None:
            messagebox.showwarning("Cảnh báo","Chưa load dữ liệu!")
            return

        # Top 10 game tích cực
        top10_pos = top_n(self.df, 'positive_ratings', 10)
        plot_bar(top10_pos['name'], top10_pos['positive_ratings'],
                 title="Top 10 trò chơi tích cực nhất", xlabel="Tên game", ylabel="Lượt đánh giá")

        # Top 10 game tiêu cực
        top10_neg = top_n(self.df, 'negative_ratings', 10)
        plot_bar(top10_neg['name'], top10_neg['negative_ratings'],
                 title="Top 10 trò chơi tiêu cực nhất", xlabel="Tên game", ylabel="Lượt đánh giá")

        # Top 10 thời gian chơi trung bình
        top10_avg = top_n(self.df, 'average_playtime', 10)
        plot_bar(top10_avg['name'], top10_avg['average_playtime'],
                 title="Top 10 thời gian chơi trung bình", xlabel="Tên game", ylabel="Thời gian chơi (phút)")

        # Phân bố Miễn phí / Trả phí
        counts = count_game_type(self.df)
        plot_bar(counts.index, counts.values,
                 title="Phân bố Miễn phí vs Trả phí", xlabel="Loại game", ylabel="Số lượng", rotate_x=0)

        # Top 10 thể loại
        top10_genres_list = top_genres(self.df, 10)
        plot_bar(top10_genres_list.index, top10_genres_list.values,
                 title="Top 10 thể loại game phổ biến", xlabel="Thể loại", ylabel="Số lượng")

        # Top 10 nền tảng
        top10_platform_list = top_platforms(self.df, 10)
        plot_bar(top10_platform_list.index, top10_platform_list.values,
                 title="Top 10 nền tảng phổ biến", xlabel="Nền tảng", ylabel="Số lượng")

        # Thời gian chơi trung bình theo loại game
        avg_time = avg_playtime_by_type(self.df)
        plot_bar(avg_time.index, avg_time.values,
                 title="Thời gian chơi trung bình: Miễn phí vs Trả phí",
                 xlabel="Loại game", ylabel="Thời gian chơi trung bình (phút)")

        messagebox.showinfo("Thông báo", "Đã xuất tất cả biểu đồ!")

def main():
    root = tk.Tk()
    app = SteamApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
