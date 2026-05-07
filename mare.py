import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Cria o eixo do tempo
t = np.linspace(0, 24, 1000)  # 24 horas

# Cria uma maré senoidal fictícia
mare = 1.5 * np.sin(2 * np.pi * t / 12.42)

# Cria o gráfico
plt.figure(figsize=(10, 4))
plt.plot(t, mare)

# Títulos e legendas
plt.title('Maré Senoidal')
plt.xlabel('Tempo (horas)')
plt.ylabel('Nível do mar (m)')

plt.plot(t, mare*2)

# Grade
plt.grid(True)

# Salva a figura em PNG
plt.savefig('mare_senoidal.png', dpi=300, bbox_inches='tight')

# Mostra o gráfico na tela
#plt.show()