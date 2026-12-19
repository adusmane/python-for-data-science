Part of the Training Piscine Python for Data Science curriculum.
The goal is to learn how to load, manipulate, and visualize datasets using Python's data science libraries.

Project Structure

P2/
├── ex00/
│   └── load_csv.py          # Dataset loader
├── ex01/
│   ├── load_csv.py          # Dataset loader (copied)
│   └── aff_life.py          # Life expectancy visualization
├── ex02/
│   ├── load_csv.py          # Dataset loader (copied)
│   └── aff_pop.py           # Population comparison visualization
└── ex03/
    ├── load_csv.py          # Dataset loader (copied)
    └── projection_life.py   # GDP vs Life Expectancy analysis


Getting Started
Prerequisites
Python 3.10

Required Python packages

Installation
1. Clone the repository
bash
git clone <repository-url>
cd P2
2. Install required packages
bash
# Install all required packages
pip3 install --user pandas matplotlib seaborn scipy

# Or install one by one
pip3 install --user pandas
pip3 install --user matplotlib
pip3 install --user seaborn
pip3 install --user scipy
3. Fix NumPy compatibility (if needed)
If you encounter NumPy version errors:

bash
# Downgrade to compatible version
pip3 install --user "numpy<2.0" --force-reinstall

# Or upgrade matplotlib
pip3 install --user --upgrade matplotlib
4. Verify installation
bash
python3 -c "import pandas; import matplotlib; import seaborn; import scipy; print('✅ All packages installed successfully!')"
Data Files
Place the following CSV files in the project root directory:

life_expectancy_years.csv

population_total.csv

income_per_person_gdppercapita_ppp_inflation_adjusted.csv

Note: Data files are from Gapminder.org under CC-BY license.

Exercises


Exercise 00: Load my Dataset
Directory: ex00/
File: load_csv.py

Load a CSV dataset and display its dimensions.

bash
cd ex00
python3 load_csv.py
Expected Output:

text
Loading dataset of dimensions (195, 302)
                  country  1800  1801  1802  1803 ...
0             Afghanistan  28.2  28.2  28.2  28.2 ...
...
Exercise 01: Draw my Country
Directory: ex01/
Files: load_csv.py, aff_life.py

Display life expectancy over time for a specific country.

bash
cd ex01
python3 aff_life.py
Expected Output: A line graph showing life expectancy from 1800 to 2100.

Exercise 02: Compare my Country
Directory: ex02/
Files: load_csv.py, aff_pop.py

Compare population growth between two countries from 1800 to 2050.

bash
cd ex02
python3 aff_pop.py
Expected Output: A line graph showing population comparison with two lines.

Exercise 03: Draw my Year
Directory: ex03/
Files: load_csv.py, projection_life.py

Analyze the relationship between GDP per capita and life expectancy for the year 1900.

bash
cd ex03
python3 projection_life.py
Expected Output: A scatter plot showing GDP per capita against life expectancy for 1900.

Visualizations
Exercise 01: Life Expectancy
https://screenshots/ex01_life_expectancy.png

Exercise 02: Population Comparison
https://screenshots/ex02_population.png

Exercise 03: GDP vs Life Expectancy
https://screenshots/ex03_gdp_life.png


Technical Details
Code Standards
Python Version: 3.10

Linter: flake8 (alias norminette)

Style Guide: PEP 8

bash
# Check code style
flake8 ex00/load_csv.py
flake8 ex01/aff_life.py
flake8 ex02/aff_pop.py
flake8 ex03/projection_life.py
Key Functions
load(path: str) -> pd.DataFrame
Loads a CSV file and displays its dimensions.

python
from load_csv import load
data = load("life_expectancy_years.csv")
display_country_life_expectancy(country: str, data: pd.DataFrame)
Displays life expectancy for a given country.

python
from aff_life import display_country_life_expectancy
display_country_life_expectancy("France", data)
display_population_comparison(country1: str, country2: str, data: pd.DataFrame)
Compares population between two countries.

python
from aff_pop import display_population_comparison
display_population_comparison("France", "Germany", data)
display_gdp_vs_life_expectancy(year: int, gdp_data: pd.DataFrame, life_data: pd.DataFrame)
Shows GDP vs Life Expectancy for a given year.

python
from projection_life import display_gdp_vs_life_expectancy
display_gdp_vs_life_expectancy(1900, gdp_data, life_data)

Testing
Run individual tests
bash
# Test Exercise 00
cd ex00 && python3 load_csv.py

# Test Exercise 01
cd ex01 && python3 aff_life.py

# Test Exercise 02
cd ex02 && python3 aff_pop.py

# Test Exercise 03
cd ex03 && python3 projection_life.py
Run all tests
Create a test script test_all.py:

python
import os
import subprocess

def run_test(exercise, script):
    print(f"\n{'='*60}")
    print(f"Testing {exercise}: {script}")
    print('='*60)
    os.chdir(exercise)
    result = subprocess.run(['python3', script], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("Errors:", result.stderr)
    os.chdir('..')

def main():
    tests = [
        ('ex00', 'load_csv.py'),
        ('ex01', 'aff_life.py'),
        ('ex02', 'aff_pop.py'),
        ('ex03', 'projection_life.py')
    ]

    for exercise, script in tests:
        run_test(exercise, script)

if __name__ == "__main__":
    main()

    Troubleshooting
Common Issues


1. pip3 install --user "numpy<2.0" --force-reinstall
2. ModuleNotFoundError
text
ModuleNotFoundError: No module named 'pandas'
Solution:

bash
pip3 install --user pandas matplotlib seaborn scipy
3. Permission Denied
text
PermissionError: [Errno 13] Permission denied
Solution:

bash
pip3 install --user pandas matplotlib seaborn scipy
4. Graph Not Displaying
text
UserWarning: Matplotlib is currently using agg
Solution:

bash
Install tkinter
sudo apt-get install python3-tk

Or use a different backend
export MPLBACKEND=TkAgg
Virtual Environment (Recommended)
For a clean environment:

bash
Create virtual environment
python3 -m venv venv

activate it
source venv/bin/activate

Install packages
pip install pandas matplotlib seaborn scipy

Run your code
cd ex00
python load_csv.py


Results and Insights
Exercise 03 Findings (1900)
From the analysis of 186 countries in 1900:

Correlation: 0.658 (moderate positive correlation)

P-value: 1.856e-24 (highly significant)

Average Life Expectancy: 34.2 years

Average GDP: $1,979.98

This shows a clear relationship between economic prosperity and health outcomes, even in 1900.


Resources
Gapminder Dat

Pandas Documentation

Matplotlib Documentation

Seaborn Documentation

SciPy Documentation



Contributors
cdusmane


License
42 school ,

Checklist
☑ Exercise 00: Load CSV dataset
☑ Exercise 01: Display life expectancy graph
☑ Exercise 02: Compare population between countries
☑ Exercise 03: Analyze GDP vs Life Expectancy
☑ Code follows PEP 8 standards
☑ Functions have docstrings
☑ Error handling implemented
☑ Graphs have titles and labels
