# Data Visualisation Practice Using NumPy and Matplotlib
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np


months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
vals24, vals25 = [5, 3, 5, 5, 3, 4, 3, 6, 4, 4, 6, 7], [4, 3, 4, 4, 3, 4, 5, 2, 3, 4, 3, 10]

w, x = 0.4, np.arange(len(months))

fig, ax = plt.subplots()
ax.bar(x - w/2, vals24, width=w, label='2024')
ax.bar(x + w/2, vals25, width=w, label='2025')

ax.set_xticks(x)
ax.set_xticklabels(months)
ax.set_ylabel('Number of Books Read')
ax.set_title('Reading Chart 2024-25')
ax.legend()
plt.show()
