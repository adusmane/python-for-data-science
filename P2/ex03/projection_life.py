import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from load_csv import load


def convert_gdp(value):
    """Convert GDP value with 'k' suffix to float."""
    if isinstance(value, str):
        if 'k' in value:
            return float(value.replace('k', '')) * 1000
        return float(value)
    return float(value)


def display_gdp_vs_life_expectancy(year: int, gdp_data: pd.DataFrame,
                                   life_data: pd.DataFrame) -> None:
    """
    Display GDP per capita vs Life Expectancy for a given year.

    Args:
        year (int): The year to analyze
        gdp_data (pd.DataFrame): GDP per capita dataset
        life_data (pd.DataFrame): Life expectancy dataset
    """
    try:
        year_str = str(year)

        if year_str not in gdp_data.columns:
            print(f"Error: Year {year} not found in GDP dataset.")
            return
        if year_str not in life_data.columns:
            print(f"Error: Year {year} not found in Life Expectancy dataset.")
            return

        gdp_year = gdp_data[['country', year_str]].copy()
        life_year = life_data[['country', year_str]].copy()

        gdp_year.columns = ['country', 'gdp']
        life_year.columns = ['country', 'life_expectancy']

        merged_data = pd.merge(gdp_year, life_year, on='country', how='inner')

        merged_data = merged_data.dropna()

        merged_data['gdp'] = merged_data['gdp'].apply(convert_gdp)
        merged_data['life_expectancy'] = pd.to_numeric(
            merged_data['life_expectancy'], errors='coerce'
        )

        merged_data = merged_data.dropna()

        plt.figure(figsize=(12, 8))
        plt.scatter(merged_data['gdp'], merged_data['life_expectancy'],
                    alpha=0.6, s=50, color='blue')

        title = f'Life Expectancy vs GDP per Capita ({year})'
        plt.title(title, fontsize=14)
        plt.xlabel('GDP per Capita (PPP, inflation adjusted)', fontsize=12)
        plt.ylabel('Life Expectancy (years)', fontsize=12)

        plt.xscale('log')

        def format_gdp(value, pos):
            if value >= 1_000_000:
                return f'${value/1_000_000:.1f}M'
            elif value >= 1_000:
                return f'${value/1_000:.1f}K'
            else:
                return f'${value:.0f}'

        plt.gca().xaxis.set_major_formatter(
            plt.FuncFormatter(format_gdp)
        )

        plt.grid(True, alpha=0.3)

        correlation = stats.pearsonr(
            merged_data['gdp'], merged_data['life_expectancy']
        )
        plt.text(0.05, 0.95, f'Correlation: r = {correlation[0]:.3f}',
                 transform=plt.gca().transAxes, fontsize=10,
                 verticalalignment='top',
                 bbox=dict(boxstyle='round', alpha=0.1))

        plt.tight_layout()
        plt.show()

        print(f"\nStatistics for year {year}:")
        print(f"Number of countries: {len(merged_data)}")
        print(f"Correlation coefficient: {correlation[0]:.3f}")
        print(f"P-value: {correlation[1]:.3e}")
        avg_life = merged_data['life_expectancy'].mean()
        print(f"Average life expectancy: {avg_life:.1f} years")
        avg_gdp = merged_data['gdp'].mean()
        print(f"Average GDP: ${avg_gdp:.2f}")

    except Exception as e:
        print(f"Error displaying GDP vs Life Expectancy: {e}")


def main():
    """Main function to test the display_gdp_vs_life_expectancy function."""
    gdp_path = "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    gdp_data = load(gdp_path)
    life_data = load("life_expectancy_years.csv")

    if gdp_data is not None and life_data is not None:
        display_gdp_vs_life_expectancy(1900, gdp_data, life_data)


if __name__ == "__main__":
    main()
