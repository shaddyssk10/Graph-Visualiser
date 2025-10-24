import matplotlib.pyplot as plt

# Taking input from user
data = input("Enter numbers separated by spaces: ")

# Converting input string into a list of integers
data = list(map(int, data.split()))

# Creating x values for plotting
x = list(range(1, len(data) + 1))

# Create a figure with subplots (2 rows, 3 columns)
plt.figure(figsize=(14, 8))

# --- Line Graph ---
plt.subplot(2, 3, 1)
plt.plot(x, data, marker='o', color='b')
plt.title("Line Graph")
plt.xlabel("Index")
plt.ylabel("Values")

# --- Bar Graph ---
plt.subplot(2, 3, 2)
plt.bar(x, data, color='orange')
plt.title("Bar Graph")
plt.xlabel("Index")
plt.ylabel("Values")

# --- Horizontal Bar Graph ---
plt.subplot(2, 3, 3)
plt.barh(x, data, color='green')
plt.title("Horizontal Bar Graph")
plt.xlabel("Values")
plt.ylabel("Index")

# --- Pie Chart ---
plt.subplot(2, 3, 4)
plt.pie(data, labels=[f"Item {i}" for i in x], autopct='%1.1f%%')
plt.title("Pie Chart")

# --- Histogram ---
plt.subplot(2, 3, 5)
plt.hist(data, bins=5, color='purple', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Value Range")
plt.ylabel("Frequency")

# Adjust spacing between plots
plt.tight_layout()

# Show all graphs in one frame
plt.show()
