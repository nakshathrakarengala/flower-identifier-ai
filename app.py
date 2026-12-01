import gradio as gr
import tensorflow as tf
import numpy as np
import json

# Load the trained model
model = tf.keras.models.load_model("flower_model.keras")

# Load flower names
with open("class_names.json", "r") as f:
    class_names = json.load(f)


def predict_flower(image):
    # Resize image
    image = image.resize((224, 224))

    # Convert image to NumPy array
    img_array = np.array(image)

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)

    # MobileNetV2 preprocessing
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        img_array
    )

    # Make prediction
    prediction = model.predict(img_array, verbose=0)[0]

    # Get highest probability
    predicted_index = np.argmax(prediction)
    confidence = float(prediction[predicted_index])

    # Confidence threshold
    if confidence < 0.60:
        return {"Not sure": 1.0}

    # Return flower probabilities
    results = {
        class_names[i]: float(prediction[i])
        for i in range(len(class_names))
    }

    return results


app = gr.Interface(
    fn=predict_flower,
    inputs=gr.Image(
        type="pil",
        label="Upload a flower image"
    ),
    outputs=gr.Label(
        num_top_classes=5,
        label="Prediction"
    ),
    title="🌸 Flower Identifier AI",
    description=(
        "Upload a flower image and the AI will identify "
        "Daisy, Dandelion, Rose, Sunflower, or Tulip."
    )
)

app.launch()