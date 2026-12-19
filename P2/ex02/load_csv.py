import pandas as pd


def load(path: str) -> pd.DataFrame:
    """
    Load a CSV dataset from the given path and display its dimensions.

    Args:
        path (str): Path to the CSV file

    Returns:
        pd.DataFrame: Loaded dataset or None if an error occurs
    """
    try:
        data = pd.read_csv(path)

        rows, cols = data.shape
        print(f"Loading dataset of dimensions ({rows}, {cols})")

        return data

    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: File '{path}' is empty.")
        return None
    except pd.errors.ParserError:
        print(f"Error: File '{path}' has invalid format.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Main function to test the load function."""
    data = load("life_expectancy_years.csv")
    if data is not None:
        print(data)

    print("\nTesting with invalid path:")
    load("nonexistent_file.csv")


if __name__ == "__main__":
    main()
