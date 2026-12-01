Model Card — Flower Identifier AI

1. Model Overview

Project: Flower Identifier AI

Model: MobileNetV2 with Transfer Learning

Task: Multi-class flower image classification

The model identifies five types of flowers from an uploaded image.

2. Flower Classes

The model can identify:

- Daisy
- Dandelion
- Roses
- Sunflowers
- Tulips

3. Dataset

The project uses the TensorFlow Flowers dataset.

The dataset contains 3,670 images across five flower classes.

The images were resized to 224 × 224 pixels before being given to the model.

4. Model Training

The project first used a basic CNN as a baseline model.

A MobileNetV2 model pretrained on ImageNet was then used for transfer learning.

The MobileNetV2 base was initially frozen and a new classification layer was trained.

After that, the last 30 layers of the MobileNetV2 base were unfrozen and fine-tuned using a low learning rate.

5. Performance

Model| Accuracy
Baseline CNN| 68.26%
MobileNetV2| 86.96%
Fine-tuned MobileNetV2| 91.00%
Final Test Accuracy| 94.01%

6. Classification Results

Flower| Precision| Recall| F1-Score
Daisy| 97.78%| 92.63%| 95.14%
Dandelion| 92.96%| 97.78%| 95.31%
Roses| 91.49%| 89.58%| 90.53%
Sunflowers| 97.06%| 94.29%| 95.65%
Tulips| 91.87%| 94.17%| 93.00%

The final evaluation was performed on a separate held-out test set containing 551 images.

7. Application

The trained model is connected to a Gradio web application.

Users can upload a flower image and receive the predicted flower class along with prediction confidence.

The application also includes a confidence threshold. If the model confidence is below 60%, it displays "Not sure".

8. Intended Use

This project is intended for:

- Educational purposes
- Demonstrating image classification
- Demonstrating transfer learning
- Basic flower identification

9. Limitations

The model can identify only the five flower classes included in the dataset.

Performance may decrease when images have unusual lighting, backgrounds, image quality, angles, or flowers that are not represented in the training dataset.

The model should not be considered a professional botanical identification system.

10. Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- Gradio
- NumPy
- Pillow
- Google Colab
- GitHub

11. Project Files

The main project files are:

flower-identifier/
├── app.py
├── flower_model.keras
├── class_names.json
├── requirements.txt
├── README.md
└── MODEL_CARD.md