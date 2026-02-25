import matplotlib.pyplot as plt
#plotting 
def plot_column(df, column_name):
    if column_name not in df.columns:
        print(f"Error: Column '{column_name}' not found in data.")
        return

    # Plot the column
    df.plot(x='Month', y=column_name, kind='line', marker='o')
    plt.title(f"{column_name} Data Over Time")
    plt.xlabel("Month")
    plt.ylabel(column_name)
    plt.grid(True)
    plt.show()
    