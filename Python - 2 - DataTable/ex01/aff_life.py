import matplotlib.pyplot as plt
from load_csv import load


def draw_life_expectancy(path: str, country: str) -> None:
    """Plot the life expectancy over the years for one country.

    Loads the CSV file at path, selects the row of the given country
    and displays a line plot with a title and axis labels.
    Prints the error and returns if the file or the country is invalid.
    """
    try:
        df = load(path)
        if df is None:
            return
        country_name = df.set_index("country").loc[country]
        plt.plot(country_name.index.astype(int), country_name.values)
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.show()
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None


def main():
    """Plot the life expectancy of Lebanon from the Gapminder dataset."""
    draw_life_expectancy("life_expectancy_years.csv", "Lebanon")


if __name__ == "__main__":
    main()
