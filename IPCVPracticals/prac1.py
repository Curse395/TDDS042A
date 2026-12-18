from pathlib import Path

import cv2

image_path = Path(__file__).with_name("image.jpg")
output_path = Path(__file__).with_name("opencvimage.jpg")

image = cv2.imread(str(image_path))
if image is None:
    raise FileNotFoundError(f"Could not load image: {image_path}")

cv2.imshow("original image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

if not cv2.imwrite(str(output_path), image):
    raise OSError(f"Could not save image: {output_path}")