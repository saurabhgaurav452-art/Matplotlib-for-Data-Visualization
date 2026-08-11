import matplotlib.pyplot as plt
import numpy as np

days = np.arange(1, 11)
sales_in_cr = np.array([2.5, 3.2, 6.5, 2.3, 5.4, 8.4, 2.4, 3.4, 10.5, 15.7])

plt.figure(figsize=(10,5))
plt.style.use('fast')
plt.plot(days, sales_in_cr, marker='o',
color='b', label= 'Sales_in_Crores')
plt.title('Daily Sales Over 10 Days')
plt.grid(True)
plt.xlabel('Days')
plt.ylabel('Sales (in Crores)')
plt.show()