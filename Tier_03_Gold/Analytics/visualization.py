import matplotlib.pyplot as plt

def create_bar_chart(labels, values, title="Analytics"):
    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("analytics_chart.png")
    plt.close()
    return "analytics_chart.png"
