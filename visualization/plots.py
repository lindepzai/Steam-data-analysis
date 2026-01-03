import matplotlib.pyplot as plt

def plot_bar(x, y, title="", xlabel="", ylabel="", figsize=(10,6), rotate_x=45):
    plt.figure(figsize=figsize)
    plt.bar(x, y, color='skyblue')
    plt.title(title, fontsize=14)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotate_x, ha='right')
    plt.tight_layout()
    plt.show()
