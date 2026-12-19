import pandas as pd
import matplotlib.pyplot as plt
from load_csv import load


def convert_population(value):
    """Convert population value with 'M' suffix to float."""
    if isinstance(value, str):
        if 'M' in value:
            return float(value.replace('M', '')) * 1_000_000
        return float(value)
    return float(value)


def display_population_comparison(country1: str, country2: str,
                                  data: pd.DataFrame) -> None:
    """
    Display population comparison between two countries from 1800 to 2050.

    Args:
        country1 (str): Name of the first country
        country2 (str): Name of the second country
        data (pd.DataFrame): Loaded dataset
    """
    try:
        if country1 not in data['country'].values:
            print(f"Error: Country '{country1}' not found in dataset.")
            return
        if country2 not in data['country'].values:
            print(f"Error: Country '{country2}' not found in dataset.")
            return

        year_columns = [col for col in data.columns if col != 'country']
        years = [int(year) for year in year_columns
                 if year.isdigit() and 1800 <= int(year) <= 2050]
        years.sort()
        year_cols = [str(year) for year in years]

        country1_data = data[data['country'] == country1][year_cols]
        country2_data = data[data['country'] == country2][year_cols]
        data_country1 = country1_data.values.flatten()
        data_country2 = country2_data.values.flatten()

        pop_country1 = [convert_population(val) for val in data_country1]
        pop_country2 = [convert_population(val) for val in data_country2]

        plt.figure(figsize=(12, 6))
        plt.plot(years, pop_country1, linewidth=2, label=country1)
        plt.plot(years, pop_country2, linewidth=2, label=country2)

        title = f'Population Comparison: {country1} vs {country2}'
        plt.title(title, fontsize=14)
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Population', fontsize=12)

        plt.legend(fontsize=10)

        def format_population(value, pos):
            if value >= 1_000_000:
                return f'{value/1_000_000:.1f}M'
            if value >= 1_000:
                return f'{value/1_000:.1f}K'
            return str(int(value))

        plt.gca().yaxis.set_major_formatter(
            plt.FuncFormatter(format_population)
        )

        plt.grid(True, alpha=0.3)

        plt.show()

    except Exception as e:
        print(f"Error displaying population comparison: {e}")


def main():
    """Main function to test the display_population_comparison function."""
    data = load("population_total.csv")

    if data is not None:
        display_population_comparison("France", "Germany", data)


if __name__ == "__main__":
    main()
