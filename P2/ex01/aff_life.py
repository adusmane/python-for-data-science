import pandas as pd
import matplotlib.pyplot as plt
from load_csv import load


def display_country_life_expectancy(country: str, data: pd.DataFrame) -> None:
    """
    Display life expectancy over time for a given country.

    Args:
        country (str): Name of the country to display
        data (pd.DataFrame): Loaded dataset
    """
    try:
        if country not in data['country'].values:
            print(f"Error: Country '{country}' not found in dataset.")
            return

        country_data = data[data['country'] == country]

        year_columns = [col for col in data.columns if col != 'country']

        years = sorted([int(year) for year in year_columns if year.isdigit()])
        year_cols = [str(year) for year in years]

        life_expectancy = country_data[year_cols].values.flatten()

        plt.figure(figsize=(12, 6))
        plt.plot(years, life_expectancy, linewidth=2)

        plt.title(f'Life Expectancy in {country}', fontsize=14)
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Life Expectancy (years)', fontsize=12)

        plt.grid(True, alpha=0.3)

        plt.show()

    except Exception as e:
        print(f"Error displaying country data: {e}")


def main():
    """Main function to test the display_country_life_expectancy function."""
    data = load("life_expectancy_years.csv")

    if data is not None:
        display_country_life_expectancy("France", data)


if __name__ == "__main__":
    main()
