# YOLO Model Placement

Place your trained YOLO model file here with the exact name: **best.pt**

## Model Requirements:
- File name: `best.pt`
- Format: PyTorch model (.pt)
- Trained for facial expression detection
- Classes should include: happy, sad, angry, surprise, neutral

## Example:
```
model/
└── best.pt  ← Your YOLO model goes here
```

The model will be automatically loaded by the emotion detector when the application starts.