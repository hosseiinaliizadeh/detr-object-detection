from collections import Counter
from functools import lru_cache
import cv2
import numpy as np
import gradio as gr
from transformers import pipeline

@lru_cache(maxsize=1)
def detector():
    return pipeline("object-detection", model="facebook/detr-resnet-50")

def detect(image, threshold):
    if image is None:
        raise gr.Error("Upload an image.")
    image = image.convert("RGB")
    canvas = np.array(image).copy()
    counts = Counter()
    try:
        items = detector()(image, threshold=threshold)
    except Exception as exc:
        raise gr.Error(f"Detection failed ({type(exc).__name__}). Check model download and dependencies.") from exc
    for item in items:
        b = item['box']
        label = item['label']
        counts[label] += 1
        x, y = int(b['xmin']), int(b['ymin'])
        cv2.rectangle(canvas, (x, y), (int(b['xmax']), int(b['ymax'])), (0, 255, 0), 2)
        cv2.putText(canvas, f"{label} {item['score']:.2f}", (x, max(15, y-5)), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 0), 2)
    return canvas, dict(counts)

if __name__ == '__main__':
    gr.Interface(fn=detect, inputs=[gr.Image(type="pil"), gr.Slider(0.1, 1, value=.9, label="Confidence threshold")], outputs=[gr.Image(), gr.JSON()]).launch()
