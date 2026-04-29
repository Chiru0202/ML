import numpy as np
import tensorflow as tf
import cv2
import os
from tensorflow.keras.models import load_model
from ml_models.config.config import MODEL_PATH, IMG_SIZE

model = load_model(MODEL_PATH)

def get_gradcam(image_path, last_conv_layer_name="conv2d_1"):
    img = tf.keras.preprocessing.image.load_img(image_path, target_size=IMG_SIZE)
    img_array = tf.keras.preprocessing.image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    grad_model = tf.keras.models.Model(
        [model.inputs],
        [model.get_layer(last_conv_layer_name).output, model.output]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = predictions[:, 0]

    grads = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    heatmap = np.maximum(heatmap, 0) / np.max(heatmap)
    heatmap = cv2.resize(heatmap.numpy(), IMG_SIZE)

    return heatmap


def overlay_heatmap(image_path, heatmap, alpha=0.4):
    img = cv2.imread(image_path)
    img = cv2.resize(img, IMG_SIZE)

    heatmap = np.uint8(255 * heatmap)
    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

    superimposed_img = cv2.addWeighted(img, 1 - alpha, heatmap, alpha, 0)

    return superimposed_img


# 🔥 MAIN FUNCTION (use this in backend)
def generate_gradcam(image_path):
    heatmap = get_gradcam(image_path)
    result = overlay_heatmap(image_path, heatmap)

    # Save image
    output_path = "backend/static/gradcam.jpg"
    os.makedirs("backend/static", exist_ok=True)
    cv2.imwrite(output_path, result)

    # Return URL
    return "http://127.0.0.1:5000/static/gradcam.jpg"