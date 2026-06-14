import matplotlib.pyplot as plt
import seaborn as sns

def create_dashboard(data_dict):
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    for idx, (title, values) in enumerate(data_dict.items()):
        ax = axes[idx // 2, idx % 2]
        ax.plot(values)
        ax.set_title(title)
    plt.tight_layout()
    plt.savefig("platinum_dashboard.png")
    plt.close()
    return "platinum_dashboard.png"

def correlation_heatmap(df):
    plt.figure(figsize=(12, 8))
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("correlation_heatmap.png")
    plt.close()
