import matplotlib.pyplot as plt
import numpy as np
import matplotlib

# Generate some data

x = np.linspace(0, 10, 100)
y = np.sin(x)

# Create a plot 
plt.figure(figsize=(6,4))
print(matplotlib.style.available)
# X and Y labels

plt.xlabel('X-Axis')
plt.ylabel('Y-Axis')

plt.plot(x, y, label = 'Sine Wave')
plt.title('Sine Wave plot')
# plt.style.use('sandstone')
plt.savefig('my_plot.png')
plt.show()