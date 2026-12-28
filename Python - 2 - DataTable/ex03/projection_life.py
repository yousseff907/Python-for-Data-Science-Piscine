import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from load_csv import load


def convert_to_float(value) -> float:
    """Convert a value like '3.28M', '500k' or '1200' to a float."""
    if isinstance(value, str) and value[-1].upper() in ("K", "M", "B"):
        conversion_dictionary = {"K": 10 ** 3, "M": 10 ** 6, "B": 10 ** 9}
        return float(value[:-1]) * conversion_dictionary[value[-1].upper()]
    return float(value)


def format_thousands(value: float, pos: int) -> str:
    """Format a tick value with a k suffix, for example 1000 -> 1k."""
    if value >= 1000:
        return f"{value / 1000:g}k"
    return f"{value:g}"


def get_year(df: pd.DataFrame, year: str) -> pd.Series:
    """Return the values of one year as floats, indexed by country."""
    return df.set_index("country")[year].apply(convert_to_float)


def draw_projection(income_path: str, life_path: str, year: str) -> None:
    """Plot life expectancy against income per person for one year.

    Loads both files, pairs the values by country, drops countries with
    missing data and displays a scatter plot with a log x-axis.
    """
    try:
        income_df = load(income_path)
        life_df = load(life_path)
        if income_df is None or life_df is None:
            return
        income = get_year(income_df, year)
        life = get_year(life_df, year)
        data = pd.concat([income, life], axis=1,
                         keys=["income", "life"]).dropna()
        plt.scatter(data["income"], data["life"], label=year)
        plt.xscale("log")
        plt.gca().xaxis.set_major_formatter(FuncFormatter(format_thousands))
        plt.title(year)
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.legend()
        plt.show()
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


def main():
    """Plot life expectancy against income per person for 1900."""
    try:
        draw_projection(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv",
            "life_expectancy_years.csv",
            "1900",
        )
    except KeyboardInterrupt:
        print("Interrupted")


if __name__ == "__main__":
    main()
