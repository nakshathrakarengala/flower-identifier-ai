Flower Identifier AI

AI-Based Flower Classification Using Transfer Learning

1. Introduction

Flower identification is a computer vision task in which an artificial intelligence model analyzes an image and identifies the type of flower present in it.

This project develops an AI-based Flower Identifier system that can classify flower images into five categories: Daisy, Dandelion, Roses, Sunflowers, and Tulips.

The project uses deep learning and transfer learning with the MobileNetV2 architecture. A Gradio web application is also developed so that users can upload a flower image and receive a prediction.

---

2. Problem Statement

Develop an AI-based system that can automatically identify different types of flowers from images using computer vision and deep learning techniques.

The system should:

- Accept a flower image as input.
- Process the image using a trained deep learning model.
- Predict the flower category.
- Display the prediction and confidence.
- Provide a simple web interface for users.

---

3. Objectives

The main objectives of this project are:

1. To understand image classification using deep learning.
2. To work with a real-world flower image dataset.
3. To build a baseline CNN model.
4. To improve classification using transfer learning.
5. To fine-tune a pretrained MobileNetV2 model.
6. To evaluate the model using accuracy and classification metrics.
7. To develop a simple web application using Gradio.

---

4. Dataset

The project uses the TensorFlow Flowers dataset.

The dataset contains 3,670 images belonging to five flower categories:

- Daisy
- Dandelion
- Roses
- Sunflowers
- Tulips

The images were resized to 224 × 224 pixels before being provided to the model.

---

5. Methodology

The project was developed in the following stages:

Stage 1 — Dataset Collection

The TensorFlow Flowers dataset was downloaded and explored using Google Colab.

Stage 2 — Dataset Preparation

The images were resized to 224 × 224 pixels and prepared for training and evaluation.

Stage 3 — Baseline CNN

A basic Convolutional Neural Network was developed as the initial model.

The baseline model achieved approximately 68.26% validation accuracy.

Stage 4 — Transfer Learning

MobileNetV2 pretrained on ImageNet was used as the base model.

Initially, the pretrained layers were frozen and a new classification layer was trained.

The MobileNetV2 model achieved approximately 86.96% validation accuracy.

Stage 5 — Fine-Tuning

The last 30 layers of MobileNetV2 were unfrozen and fine-tuned using a low learning rate.

The fine-tuned model achieved approximately 91% validation accuracy.

Stage 6 — Final Evaluation

A separate held-out test set containing 551 images was used for final evaluation.

The final test accuracy was 94.01%.

Stage 7 — Web Application

The trained model was connected to a Gradio web application.

Users can upload an image and receive the predicted flower category and confidence.

---

6. System Architecture

The system follows this process:

Flower Image
     ↓
Image Resizing
     ↓
MobileNetV2 Model
     ↓
Feature Extraction
     ↓
Classification Layer
     ↓
Flower Prediction
     ↓
Confidence Score
     ↓
Gradio Web Application

---

7. Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- NumPy
- Pillow
- Gradio
- Google Colab
- GitHub

---

8. Model Performance

Model| Accuracy
Baseline CNN| 68.26%
MobileNetV2| 86.96%
Fine-tuned MobileNetV2| 91.00%
Final Test Accuracy| 94.01%

The results show that transfer learning and fine-tuning significantly improved the performance compared with the baseline CNN.

---

9. Classification Results

Flower| Precision| Recall| F1-Score
Daisy| 97.78%| 92.63%| 95.14%
Dandelion| 92.96%| 97.78%| 95.31%
Roses| 91.49%| 89.58%| 90.53%
Sunflowers| 97.06%| 94.29%| 95.65%
Tulips| 91.87%| 94.17%| 93.00%

The lowest recall was observed for Roses at 89.58%.

The main confusion was between Roses and Tulips.

---

10. Web Application

A Gradio-based web application was developed for the final model.

The application allows users to:

1. Upload a flower image.
2. Process the image using the trained model.
3. View the predicted flower category.
4. View the prediction confidence.

A confidence threshold of 60% was also included. When the model confidence is below this threshold, the application displays "Not sure".

---

11. Results

The final Flower Identifier AI system achieved 94.01% accuracy on the held-out test set.

The system successfully identifies the five supported flower categories and provides predictions through a simple web interface.

---

12. Limitations

The model supports only five flower categories.

Performance may decrease for images with unusual backgrounds, lighting conditions, angles, low image quality, or flowers that are not represented in the dataset.

The system is intended mainly for educational and demonstration purposes.

---

13. Future Scope

The project can be improved in the future by:

- Adding more flower categories.
- Using a larger and more diverse dataset.
- Improving the web interface.
- Deploying the application online permanently.
- Adding image history and prediction records.
- Improving confidence handling.
- Exploring other advanced pretrained models.

---

14. Conclusion

The Flower Identifier AI project demonstrates how deep learning and transfer learning can be used for image classification.

A baseline CNN was first developed and then improved using MobileNetV2 transfer learning and fine-tuning.

The final model achieved 94.01% test accuracy and was successfully integrated into a Gradio web application.

This project provides a practical demonstration of computer vision, deep learning, transfer learning, model evaluation, and web application development.