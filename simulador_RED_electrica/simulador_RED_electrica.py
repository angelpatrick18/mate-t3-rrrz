

# -------------------------------------------------------------
# Simulación completa del modelo predictivo de red eléctrica
# Proyecto: Impacto de la falta de energía eléctrica en Cusco desarrollando un sistema predictivo
# Autor: Elaboración propia (2025)
# -------------------------------------------------------------
# Librerías necesarias
import networkx as nx
import matplotlib.pyplot as plt
import random

# ---------------------------
# PARTE 1: CONFIGURACIÓN DEL MODELO
# ---------------------------

# Matriz de adyacencia (4 nodos interconectados)
A = [
    [0, 1, 1, 0],
    [1, 0, 1, 1],
    [1, 1, 0, 1],
    [0, 1, 1, 0]
]

# Estado inicial de los nodos (1 = activo, 0 = en falla)
#controlamos ejm de fallas aqui
s = [1,1,0,1]

# Parámetro de propagación (probabilidad de que una falla se propague)
alpha = 0.3

# Número de iteraciones
Tmax = 3

# ---------------------------
# PARTE 2: MODELAMIENTO MATEMÁTICO Y SIMULACIÓN
# ---------------------------

print("=== SIMULACIÓN DEL MODELO PREDICTIVO ===\n")
print("Estado inicial de los nodos:", s)
print("(1 = activo, 0 = falla)\n")

# Iterar en el tiempo para simular la propagación de fallas
for t in range(Tmax):
    print(f"--- Iteración {t + 1} ---")
    s_new = s.copy()

    for i in range(len(A)):
        # Calcular número de vecinos en falla (k_i)
        k_i = sum(A[i][j] * (1 - s[j]) for j in range(len(A)))

        # Probabilidad de falla según la fórmula:
        # P_i(t) = 1 - (1 - alpha) ^ k_i
        P_i = 1 - (1 - alpha) ** k_i

        print(f"Nodo {i+1}: vecinos en falla = {k_i}, P_falla = {P_i:.2f}")

        # Determinar si el nodo i falla en esta iteración
        if s[i] == 1 and random.random() < P_i:
            s_new[i] = 0

    s = s_new
    print("Nuevo estado de los nodos:", s, "\n")

# ---------------------------
# PARTE 3: RESULTADOS MATEMÁTICOS
# ---------------------------

# Calcular cantidad total de nodos en falla
total_fallas = sum(1 for estado in s if estado == 0)
porcentaje_falla = (total_fallas / len(s)) * 100

print("=== RESULTADO FINAL ===")
print(f"Nodos en falla: {total_fallas} de {len(s)}")
print(f"Porcentaje total de fallas: {porcentaje_falla:.1f}%\n")

# ---------------------------
# PARTE 4: VISUALIZACIÓN GRÁFICA CON NETWORKX
# ---------------------------

# Crear el grafo y agregar nodos/enlaces
G = nx.Graph()
for i in range(len(A)):
    G.add_node(i + 1)
    for j in range(len(A)):
        if A[i][j] == 1:
            G.add_edge(i + 1, j + 1)

# Asignar color según estado final
color_map = ["green" if s[i] == 1 else "red" for i in range(len(s))]

# Dibujar grafo
plt.figure(figsize=(6, 5))
nx.draw(
    G,
    with_labels=True,
    node_color=color_map,
    node_size=1500,
    font_color="white",
    font_weight="bold"
)
plt.title("Modelo Predictivo de Red Eléctrica (Simulación de Fallas)")
plt.show()

# ---------------------------
# PARTE 5: INTERPRETACIÓN
# ---------------------------

print("Interpretación:")
print("Los nodos en color rojo representan subestaciones afectadas por fallas,")
print("mientras que los verdes permanecen activos. El modelo demuestra cómo")

