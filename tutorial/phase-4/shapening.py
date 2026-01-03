import cv2
import numpy as np
#loading a image

load = cv2.imread("tutorial\phase-4\profile.jpg")

#sharpening

kernel_matrix = np.array([
    [0,-1,0],
    [-1,5,-1],
    [0,-1,0]
    ])
# -1 → The output image will have the same depth (bit depth) as the input image.

# If your input is an 8-bit image (uint8 → values from 0 to 255), the output will also stay 8-bit.

# This is the most common setting when you don’t want to change the data type.

shap_image = cv2.filter2D(load,0,kernel_matrix)

display = cv2.imshow("sharpened_image",shap_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

save = cv2.imwrite("sharp_image.png",shap_image)