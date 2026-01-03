import cv2

# Load image
load = cv2.imread("tutorial/phase-6/image.png")
gray = cv2.cvtColor(load, cv2.COLOR_BGR2GRAY)

# Apply threshold
# Pixels above 220 → white (255)

# Pixels below 220 → black (0)
# This helps in separating shapes from the background.
_, thres = cv2.threshold(gray, 220, 255, cv2.THRESH_BINARY)

# Find contours
# contours → list of all the shape outlines.

# hierarchy → tells about shape inside shape (like donut hole)
contours, hierarchy = cv2.findContours(thres, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# Loop through each contour
for cnt in contours:
    # Approximate the contour
    approx = cv2.approxPolyDP(cnt, 0.01*cv2.arcLength(cnt, True), True)
#    So approxPolyDP simplifies the contour into a polygon. true means for the closed shape
    corners = len(approx)

    # Detect shape
    if corners == 3:
        shape = "Triangle"
    elif corners == 4:
        shape = "Square/Rectangle"
    elif corners == 5:
        shape = "Pentagon"
    elif corners == 6:
        shape = "Hexagon"
    elif corners > 7:
        shape = "Circle"
    else:
        shape = "Unknown"

    # Draw the contour
    cv2.drawContours(load, [approx], 0, (0, 255, 0), 4)

    # Get position for text
    x = approx.ravel()[0]
    y = approx.ravel()[1] - 10

    # Put the shape name
    cv2.putText(load, shape, (x, y), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)

# Show the result
cv2.imshow("detection", load)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("detection.jpg", load)
