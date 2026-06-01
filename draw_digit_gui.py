
import customtkinter as ctk
from PIL import Image, ImageDraw
import numpy as np
from tensorflow.keras.models import load_model
import time

# Load trained model
model = load_model("digit_model.h5")

# UI setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("AI Digit Recognition System")
app.state("zoomed")

# Canvas image (for drawing)
image = Image.new("L", (280, 280), 0)
draw = ImageDraw.Draw(image)

# ---------------- DRAW FUNCTION ----------------
def paint(event):
    x1, y1 = event.x - 10, event.y - 10
    x2, y2 = event.x + 10, event.y + 10

    canvas.create_oval(x1, y1, x2, y2, fill="white", outline="white")
    draw.ellipse([x1, y1, x2, y2], fill=255)

# ---------------- PREDICT FUNCTION ----------------
def predict():
    result_label.configure(text="...", text_color="yellow")

    layers = [
        "Input Layer Processing...",
        "Convolution Layer 1...",
        "ReLU Activation...",
        "Max Pooling...",
        "Convolution Layer 2...",
        "Feature Flattening...",
        "Dense Layer Processing...",
        "Final Decision..."
    ]

    # Fake ANN processing animation
    for step in layers:
        status_label.configure(text=step)
        app.update()
        time.sleep(0.4)

    # Prepare image
    img = image.resize((28, 28))
    img = np.array(img) / 255.0
    img = img.reshape(1, 28, 28, 1)

    # Prediction
    pred = model.predict(img)
    digit = np.argmax(pred)
    confidence = np.max(pred) * 100

    # Show result
    result_label.configure(text=f"{digit}", text_color="#00FFAA")
    status_label.configure(text=f"Prediction Complete ✅\n Confidence: {confidence:.2f}%")

# ---------------- CLEAR FUNCTION ----------------
def clear():
    canvas.delete("all")
    draw.rectangle([0, 0, 280, 280], fill=0)
    result_label.configure(text="?", text_color="white")
    status_label.configure(text="Draw a digit")

# ---------------- UI DESIGN ----------------

title = ctk.CTkLabel(
    app,
    text="🧠 AI Handwritten Digit Recognition",
    font=("Arial", 30, "bold")
)
title.pack(pady=20)

main_frame = ctk.CTkFrame(app)
main_frame.pack(pady=10)

# Canvas
canvas = ctk.CTkCanvas(main_frame, width=350, height=350, bg="black")
canvas.pack(padx=20, pady=20)
canvas.bind("<B1-Motion>", paint)

# Result
result_label = ctk.CTkLabel(
    app,
    text="?",
    font=("Arial", 80, "bold"),
    text_color="white"
)
result_label.pack(pady=10)

# Status (processing text)
status_label = ctk.CTkLabel(
    app,
    text="Draw a digit",
    font=("Arial", 18)
)
status_label.pack(pady=5)

# Buttons
btn_frame = ctk.CTkFrame(app, fg_color="transparent")
btn_frame.pack(pady=20)

ctk.CTkButton(
    btn_frame,
    text="Predict",
    command=predict,
    width=160,
    height=45
).grid(row=0, column=0, padx=10)

ctk.CTkButton(
    btn_frame,
    text="Clear",
    command=clear,
    width=160,
    height=45,
    fg_color="#FF4B4B",
    hover_color="#AA0000"
).grid(row=0, column=1, padx=10)

# Run app
app.mainloop()