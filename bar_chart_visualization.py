import matplotlib.pyplot as plt
import numpy as np

categories = ["A", "B", "C"]
values = [20, 35, 30]

plt.title("simple Line Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")

plt.bar(categories, values)
plt.show()

