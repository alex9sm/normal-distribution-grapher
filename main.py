import argparse
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


def plot_normal_distribution(mean: float, std: float, value: float, side: str, output_file: str = "output.png"):
    
    if std <= 0:
        raise ValueError("std must be positive.")
    if side not in ("above", "below"):
        raise ValueError("side must be either above or below")

    # create x range
    x = np.linspace(mean - 4 * std, mean + 4 * std, 1000)
    y = norm.pdf(x, mean, std)

    # plot
    plt.figure(figsize=(6, 4))
    plt.plot(x, y, color="blue", linewidth=1.2)

    # shade
    if side == "below":
        x_fill = np.linspace(mean - 4 * std, value, 500)
        prob = norm.cdf(value, mean, std)
    else:
        x_fill = np.linspace(value, mean + 4 * std, 500)
        prob = 1 - norm.cdf(value, mean, std)

    y_fill = norm.pdf(x_fill, mean, std)
    plt.fill_between(x_fill, y_fill, color="red", alpha=0.8)

    # probability
    prob_text = f"P(X {'<' if side == 'below' else '>'} {value}) = {prob:.4f}"
    plt.text(mean, max(y) * 0.9, prob_text, ha="center", color="black", fontsize=10)

    # save
    plt.savefig(output_file, bbox_inches="tight", dpi=150)
    plt.close()
    print(f"Saved plot to {output_file}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mean", type=float, required=True)
    parser.add_argument("--std", type=float, required=True)
    parser.add_argument("--value", type=float, required=True)
    parser.add_argument("--side", type=str, required=True)

    args = parser.parse_args()

    plot_normal_distribution(args.mean, args.std, args.value, args.side)


if __name__ == "__main__":
    main()