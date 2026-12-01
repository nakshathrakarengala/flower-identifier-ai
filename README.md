# 🌸 Flower Identifier AI

An AI-based flower classification project that identifies five different types of flowers from an uploaded image.

## 🌼 Flower Classes

The model can identify:

- Daisy
- Dandelion
- Roses
- Sunflowers
- Tulips

## 🤖 Model

The project uses **MobileNetV2 Transfer Learning**.

The model was first trained with the MobileNetV2 base frozen and then fine-tuned by unfreezing the last 30 layers.

## 📊 Results

| Model | Accuracy |
|---|---:|
| Baseline CNN | 68.26% |
| MobileNetV2 | 86.96% |
| Fine-tuned MobileNetV2 | 91.00% |
| Final Test Accuracy | **94.01%** |

### Classification Results

- Daisy F1-score: 95.14%
- Dandelion F1-score: 95.31%
- Roses F1-score: 90.53%
- Sunflowers F1-score: 95.65%
- Tulips F1-score: 93.00%

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- Gradio
- NumPy
- Pillow
- Google Colab
- GitHub

## 📁 Project Files

```text
flower-identifier/
│
├── app.py
├── flower_model.keras
├── class_names.json
├── requirements.txt
├── README.md
└── MODEL_CARD.md