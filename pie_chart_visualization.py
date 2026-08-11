import matplotlib.pyplot as plt
import numpy as np

sizes = [40, 35, 25]
labels = ["A", "B", "C"]

plt.pie(sizes, labels=labels, autopct="%1.2f%%")
plt.show()