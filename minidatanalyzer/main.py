import pandas as pd
from analyzer import plot_column
import matplotlib.pyplot as plt
from graph_trend import longest_trend_graph
from sorting import merge_sort
from searching import binary_search
# load the data 
data = pd.read_csv("airtravel.csv")
data.columns = [col.strip().strip('"') for col in data.columns]

# Plot all years together
for year in ["1958", "1959", "1960"]:
    plt.plot(data["Month"], data[year], marker='o', label=year)

plt.title("Monthly Data for 1958-1960")
plt.xlabel("Month")
plt.ylabel("Value")
plt.grid(True)
plt.legend()
plt.savefig("monthly_airtravel.png")
plt.show()
# print and compute yearly growth 
print("\nYearly Change Comparison:")
for i in range(1, len(["1958", "1959", "1960"])):
    prev_year = ["1958", "1959", "1960"][i-1]
    curr_year = ["1958", "1959", "1960"][i]
    change = data[curr_year].sum() - data[prev_year].sum()
    print(f"{prev_year} → {curr_year}: Total Change = {change}")

# highest number of passenger each year
print("\nMonth with Highest Value Each Year:")
for year in ["1958", "1959", "1960"]:
    max_month = data["Month"][data[year].idxmax()]
    max_value = data[year].max()
    print(f"{year}: {max_month} with {max_value}")

# summary stats 
print("\nSummary Statistics for Each Year:")
for year in ["1958", "1959", "1960"]:
    mean_val = data[year].mean()
    max_val = data[year].max()
    min_val = data[year].min()
    std_val = data[year].std()
    print(f"{year}: mean={mean_val:.2f}, max={max_val}, min={min_val}, std={std_val:.2f}")

# longest increasing trend using graph + DFS

print("\nLongest Increasing Trend:")

for year in ["1958", "1959", "1960"]:
    arr = data[year].tolist()
    length, start, end = longest_trend_graph(arr)

    start_month = data["Month"].iloc[start]
    end_month = data["Month"].iloc[end]

    print(f"{year}: {length} months ({start_month} → {end_month})")

# sorting 1960 data 
sorted_values = merge_sort(data["1960"].tolist())
print("Sorted 1960 values:", sorted_values)
# print the index of 400 in the sorted 1960 data
arr = merge_sort(data["1960"].tolist())
index = binary_search(arr, 400)

if index != -1:
    print("Found 400 at index:", index)
else:
    print("400 not found")