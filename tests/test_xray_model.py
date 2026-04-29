import os
from ml_models.inference.predict import predict_xray

def test_folder(folder_path, label):
    correct = 0
    total = 0

    for img in os.listdir(folder_path)[:20]:  # test 20 images
        path = os.path.join(folder_path, img)
        result = predict_xray(path)

        print(f"{img} → {result}")

        if result["prediction"] == label:
            correct += 1
        total += 1

    accuracy = correct / total
    print(f"\n{label} Accuracy: {accuracy:.2f}\n")


# Test NORMAL images
test_folder("dataset/xray/test/NORMAL", "NORMAL")

# Test PNEUMONIA images
test_folder("dataset/xray/test/PNEUMONIA", "PNEUMONIA")