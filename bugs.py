import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.image as mpimg
from matplotlib.offsetbox import OffsetImage, AnnotationBbox

# --- Clasificador con slope A ---
def classify(x1, x2, A):
    return 1 if x2 >= A * x1 else 0

# --- Dataset: incluye explícitamente el origen (0,0) ---
dataset = [
    (0.0, 0.0, 0),  # origen
    (0.2, 1.0, 1),
    (0.3, 0.9, 1),
    (1.0, 0.3, 0),
    (0.9, 0.2, 0),
]

st.title("Bugs (Slope Only, No Bias)")

# --- Botones para slope A ---
if "A" not in st.session_state:
    st.session_state.A = 1.0

col1, col2 = st.columns(2)
with col1:
    if st.button("Decrease slope (-)"):
        st.session_state.A -= 0.5
with col2:
    if st.button("Increase slope (+)"):
        st.session_state.A += 0.5

A = st.session_state.A
st.write(f"Current slope A = {A:.2f}")

# --- Evaluar clasificación ---
results = []
for (x1, x2, target) in dataset:
    y = classify(x1, x2, A)
    results.append((x1, x2, target, y))

# --- Cargar imágenes ---
caterpillar_img = mpimg.imread("images/caterpillar.png")
ladybug_img = mpimg.imread("images/ladybird.png")

def plot_icon(ax, x, y, img, zoom=0.05):
    imagebox = OffsetImage(img, zoom=zoom)
    ab = AnnotationBbox(imagebox, (x, y), frameon=False)
    ax.add_artist(ab)

# --- Plot ---
fig, ax = plt.subplots()

# Origen como marcador X azul
ax.scatter(0, 0, c="blue", marker="x", s=100, label="Origin (0,0)")

# Dibujar el resto de los puntos
for (x1, x2, target, y) in results:
    if (x1, x2) == (0.0, 0.0):
        continue  # ya dibujamos el origen

    if y == target:
        # Clasificación correcta → usar imagen
        img = caterpillar_img if target == 1 else ladybug_img
        plot_icon(ax, x1, x2, img, zoom=0.05)
    else:
        # Clasificación incorrecta → usar X roja o verde
        img = ladybug_img if target == 1 else caterpillar_img
        plot_icon(ax, x1, x2, img, zoom=0.05)
        # Agregar anotación al lado del punto
        ax.annotate("Incorrect",
                    (x1, x2),              # coordenadas del punto
                    xytext=(10, 10),       # desplazamiento del texto en pixeles
                    textcoords="offset points",
                    color="black",
                    fontsize=8,
                    weight="bold")
        
# Recta: y = A * x
x_vals = np.linspace(0, 1.5, 100)
y_vals = A * x_vals
ax.plot(x_vals, y_vals, "b--", label=f"y = {A:.2f} * x")

ax.set_xlim(-0.1, 1.6)
ax.set_ylim(-0.1, 1.6)
ax.set_xlabel("Width (x)")
ax.set_ylabel("Length (y)")
st.pyplot(fig)

# --- Tabla de valores de la recta ---
x_table = np.linspace(0, 1.5, 10)
y_table = A * x_table
df = pd.DataFrame({"x": x_table, "y = A*x": y_table})
st.subheader("Line values (y = A * x)")
st.table(df)

# --- Explicación del cálculo ---
st.markdown(f"""
**Explanation:**
The line is defined by:

$$
y = A \\cdot x
$$

- It always passes through the origin (0,0).
- The slope **A** tilts the line.
- For each x, multiply by A to get y.
- Example: if A = {A:.2f} and x = 1.0, then y = {A:.2f}.
""")
