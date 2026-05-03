import matplotlib.pyplot as plt

plt.hist(imagen.flatten(), bins=50)
plt.title('Histograma')
plt.show()