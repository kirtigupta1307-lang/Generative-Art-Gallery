import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random
import io

def generate_art(num_shapes, shape_type):
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_facecolor("black")
    ax.axis("off")

    if shape_type == "Circles":
        for _ in range(num_shapes):
            x, y = random.random(), random.random()
            radius = random.uniform(0.01, 0.1)
            color = (random.random(), random.random(), random.random())
            circle = plt.Circle((x, y), radius, color=color, alpha=0.7)
            ax.add_patch(circle)

    elif shape_type == "Lines":
        for _ in range(num_shapes):
            x1, y1 = random.random(), random.random()
            x2, y2 = random.random(), random.random()
            color = (random.random(), random.random(), random.random())
            ax.plot([x1, x2], [y1, y2], color=color, linewidth=random.uniform(0.5, 3))

    elif shape_type == "Spirals":
        theta = np.linspace(0, 4*np.pi, num_shapes)
        r = np.linspace(0, 1, num_shapes)
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        ax.plot(x, y, color=(random.random(), random.random(), random.random()))

    st.pyplot(fig)
    # Convert figure to bytes for download
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    buf.seek(0)

    # Add download button
    st.download_button(
        label="Download Artwork",
        data=buf,
        file_name="artwork.png",
        mime="image/png"
    )

# Streamlit UI
st.title("🎨 Generative Art Gallery")
st.write("Create algorithmic art with randomness and geometry.")

num_shapes = st.slider("Number of shapes", 10, 200, 50)
shape_type = st.selectbox("Choose art style", ["Circles", "Lines", "Spirals"])

if st.button("Generate Art"):
    generate_art(num_shapes, shape_type)
