# Data Visualisation Practice Using Pandas
import pandas as pd

# Table showing the number of books I read per month in 2024 and 2025
data = {
    'Month': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    '2024': [5, 3, 5, 5, 3, 4, 3, 6, 4, 4, 6, 7],
    '2025': [4, 3, 4, 4, 3, 4, 5, 2, 3, 4, 3, 10]
}

reads = pd.DataFrame(data).set_index('Month')
print(reads)

# Table only showing reading for 2024
print('\nNumber of books I read per month in 2024\n')
print(reads['2024'])

# Table only showing reading for 2025
print('\nNumber of books I read per month in 2025\n')
print(reads['2025'])

# Sort by month 2024 (highest number of books first)
reads_sorted1 = reads.sort_values(by='2024', ascending=False)
print('\n2024: Sorted by Month (Highest Number of Books First)\n')
print(reads_sorted1['2024'])

# Sort by month 2025 (highest number of books first)
reads_sorted2 = reads.sort_values(by='2025', ascending=False)
print('\n2025: Sorted by Month (Highest Number of Books First)\n')
print(reads_sorted2['2025'])

# Calculating the Mean (rounded to the nearest integer)
mean_2024 = reads['2024'].mean()
r_2024 = round(mean_2024)
mean_2025 = reads['2025'].mean()
r_2025 = round(mean_2025)
print("\nAverage number of books per month in 2024 (mean):", r_2024)
print("\nAverage number of books per month in 2025 (mean):", r_2025)
