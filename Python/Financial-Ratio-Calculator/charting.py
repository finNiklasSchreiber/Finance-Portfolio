import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

def plot_revenue(revenue, period="annual", save_path=None):

    if period == "annual":
        labels = revenue.index.year.astype(str)

    elif period == "quarterly":
        labels = (
            "Q"
            + revenue.index.quarter.astype(str)
            + " "
            + revenue.index.year.astype(str)
        )

    else:
        raise ValueError("Period must be 'annual' or 'quarterly'")

    values = revenue.values

    # Creating the chart
    plt.figure(figsize = (10, 5))

    plt.plot(
        labels,
        values,
        marker="o",
        linewidth=2
    )

    # Grid
    plt.grid(
        True,
        alpha=0.2,
        linestyle="--"
    )

    """Titles and labels
    plt.title(
        "Revenue Development",
        fontsize=16,
        fontweight="bold",
        pad=15
    )"""

    # Determine which x-axis labels should be displayed
    number_of_points = len(labels)

    if number_of_points <= 10:
        tick_positions = range(number_of_points)
    else:
        number_of_labels = 7
        step = (number_of_points - 1) // (number_of_labels - 1)

        tick_positions = list(range(0, number_of_points, step))

        if tick_positions[-1] != number_of_points - 1:
            tick_positions.append(number_of_points - 1)

    tick_labels = [labels[i] for i in tick_positions]

    plt.xticks(
        tick_positions,
        tick_labels
    )

    plt.xlabel(
        "Period",
        fontsize=11
    )

    plt.ylabel(
        "Revenue",
        fontsize=11
    )

    # Formatting revenue values
    formatter = FuncFormatter(
        lambda x, pos: f"${x / 1_000_000_000:.0f}B"
    )

    plt.gca().yaxis.set_major_formatter(formatter)

    # Improve spacing
    plt.tight_layout()

    # Save chart if a path was provided
    if save_path:
        plt.savefig(
            save_path,
            bbox_inches="tight"
        )

    # plt.show()

def plot_balance_sheet(
    assets,
    liabilities,
    equity,
    period="annual",
    save_path=None
):
    common_index = (
        assets.index
        .intersection(liabilities.index)
        .intersection(equity.index)
    )

    assets = assets.reindex(common_index)
    liabilities = liabilities.reindex(common_index)
    equity = equity.reindex(common_index)

    if period == "annual":
        labels = assets.index.year.astype(str)

    elif period == "quarterly":
        labels = (
            "Q"
            + assets.index.quarter.astype(str)
            + " "
            + assets.index.year.astype(str)
        )

    else:
        raise ValueError("Period must be 'annual' or 'quarterly'")

    asset_values = assets.values
    liability_values = liabilities.values
    equity_values = equity.values

    # Creating the chart
    plt.figure(figsize=(10, 5))

    number_of_points = len(labels)
    x = range(number_of_points)

    width = 0.25

    plt.bar(
        [i - width for i in x],
        asset_values,
        width,
        label="Total Assets"
    )

    plt.bar(
        x,
        liability_values,
        width,
        label="Total Liabilities"
    )

    plt.bar(
        [i + width for i in x],
        equity_values,
        width,
        label="Total Equity"
    )

    # Grid
    plt.grid(
        True,
        alpha=0.2,
        linestyle="--"
    )

    # Determine which x-axis labels should be displayed
    if number_of_points <= 10:
        tick_positions = range(number_of_points)
    else:
        number_of_labels = 7
        step = (number_of_points - 1) // (number_of_labels - 1)

        tick_positions = list(range(0, number_of_points, step))

        if tick_positions[-1] != number_of_points - 1:
            tick_positions.append(number_of_points - 1)

    tick_labels = [labels[i] for i in tick_positions]

    plt.xticks(
        tick_positions,
        tick_labels
    )

    plt.xlabel(
        "Period",
        fontsize=11
    )

    plt.ylabel(
        "Value",
        fontsize=11
    )

    plt.legend()

    # Formatting balance sheet values
    formatter = FuncFormatter(
        lambda x, pos: f"${x / 1_000_000_000:.0f}B"
    )

    plt.gca().yaxis.set_major_formatter(formatter)

    # Improve spacing
    plt.tight_layout()

    # Save chart if a path was provided
    if save_path:
        plt.savefig(
            save_path,
            bbox_inches="tight"
        )