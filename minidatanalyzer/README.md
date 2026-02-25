AirTravel Time-Series Analyzer
Description:
This project analyzes monthly air travel data from 1958 to 1960 using Python. It combines data analysis, visualization, and classical DSA algorithms to extract insights, including trends, sorting, and searching.

Features:
* Plot monthly passengers for multiple years using Matplotlib
* Compute yearly growth and month with highest passengers
* Summary statistics: mean, max, min, standard deviation
* Find Longest Increasing Trend using Graph + DFS + Memoization
* Sort passenger counts using Custom Merge Sort
* Search for specific passenger values using Binary Search


Algorithms Implemented:
* DFS + Memoization for longest increasing trend
* Merge Sort for sorting
* Binary Search for searching in sorted arrays
* Array traversal and basic statistics computation


Time Complexity / Big O Analysis:
* DFS + Memoization (Longest Increasing Trend): O(n) — each node visited once, memoization avoids repeated work
* Merge Sort: O(n log n) — divide and conquer sorting
* Binary Search: O(log n) — searching in a sorted array
* Yearly growth / max month / summary stats: O(n) per year — simple array traversal


Usage:
1. Install dependencies: pandas, matplotlib
2. Run the main script: python main.py
3. Output includes:

   * Plots of monthly passengers
   * Yearly growth and highest month
   * Summary statistics
   * Longest increasing trend
   * Sorted values and binary search results


File Structure:
* main.py           # Main analysis script
* analyzer.py       # Plotting helper
* graph_trend.py    # DFS + memoization functions
* sorting.py        # Merge sort implementation
* searching.py      # Binary search implementation
* airtravel.csv     # Dataset
* README.md         # This file
* requirements.txt  # Optional: list of dependencies

