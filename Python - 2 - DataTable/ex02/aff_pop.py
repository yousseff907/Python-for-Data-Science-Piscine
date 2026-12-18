import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load
from matplotlib.ticker import FuncFormatter


def format_millions(value: float, pos: int) -> str:
    """Format a tick value as millions, for example 20000000 -> 20M."""
    return f"{value / 10 ** 6:.0f}M"


def convert_to_float(value) -> float:
    """Convert a value like '3.28M', '500k' or '1200' to a float."""
    if isinstance(value, str) and value[-1].upper() in ("K", "M", "B"):
        conversion_dictionary = {"K": 10 ** 3, "M": 10 ** 6, "B": 10 ** 9}
        return float(value[:-1]) * conversion_dictionary[value[-1].upper()]
    return float(value)


def get_population(df: pd.DataFrame, country: str) -> pd.Series:
    """Return the population of a country from 1800 to 2050 as floats."""
    row = df.set_index("country").loc[country]
    return row.loc["1800":"2050"].apply(convert_to_float)


def draw_population(path: str, first_country: str,
                    second_country: str) -> None:
    """Load a population file and plot two countries against each other."""
    try:
        df = load(path)
        if df is None:
            return
        first = get_population(df, first_country)
        second = get_population(df, second_country)
        plt.plot(first.index.astype(int), first,
                 label=first_country)
        plt.plot(second.index.astype(int), second,
                 label=second_country, color="green")
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.legend(loc="lower right")
        plt.gca().yaxis.set_major_formatter(FuncFormatter(format_millions))
        plt.show()
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


def main():
    """Plot the population of Lebanon against France."""
    try:
        draw_population("population_total.csv", "Lebanon", "France")
    except KeyboardInterrupt:
        print("Interrupted")


if __name__ == "__main__":
    main()
