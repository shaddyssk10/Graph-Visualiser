# 🎨 Multi-Graph Visualizer using Python

### 📊 A simple yet powerful Python project that visualizes data in multiple graphical forms — all in a single frame!

---

## 🧠 Overview
This project is a **Python-based data visualization tool** that takes a list of numbers as input from the user and generates **five different graphs** using the `matplotlib` library.  

It helps users easily understand and compare data through various visualization types — all displayed **together in one window** using subplots.

---

## 🚀 Features
✅ Accepts user input as a list of numbers  
✅ Displays **5 different graphs** in one frame:  
&nbsp;&nbsp;• Line Graph  
&nbsp;&nbsp;• Bar Graph  
&nbsp;&nbsp;• Horizontal Bar Graph  
&nbsp;&nbsp;• Pie Chart  
&nbsp;&nbsp;• Histogram  
✅ Uses Matplotlib’s `subplot()` feature for compact visualization  
✅ Beginner-friendly and works in any Python IDE or Google Colab  

---

## 🧩 Technologies Used
- **Python 3**
- **Matplotlib**

---

## ⚙️ How It Works
1. The user enters a list of numbers separated by spaces.  
2. The input string is converted into a list of integers.  
3. The program automatically plots **five different graphs** using the same data.  
4. All graphs are shown together in one frame for easy comparison.

---

## 💻 Code Example
```python
import matplotlib.pyplot as plt

data = input("Enter numbers separated by spaces: ")
data = list(map(int, data.split()))
x = list(range(1, len(data) + 1))

plt.figure(figsize=(14, 8))

# Line Graph
plt.subplot(2, 3, 1)
plt.plot(x, data, marker='o', color='b')
plt.title("Line Graph")

# Bar Graph
plt.subplot(2, 3, 2)
plt.bar(x, data, color='orange')
plt.title("Bar Graph")

# Horizontal Bar Graph
plt.subplot(2, 3, 3)
plt.barh(x, data, color='green')
plt.title("Horizontal Bar Graph")

# Pie Chart
plt.subplot(2, 3, 4)
plt.pie(data, labels=[f"Item {i}" for i in x], autopct='%1.1f%%')
plt.title("Pie Chart")

# Histogram
plt.subplot(2, 3, 5)
plt.hist(data, bins=5, color='purple', edgecolor='black')
plt.title("Histogram")

plt.tight_layout()
plt.show()
```
Author-Shadman_Shaddy
