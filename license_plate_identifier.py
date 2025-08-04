import cv2
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Read the image
image = cv2.imread('car1.jpg')
cv2.imshow('Original Image', image)

# Convert the image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('Grayscale Image', gray_image)

# Canny Edge Detection
canny_edge = cv2.Canny(gray_image, 170, 200)
cv2.imshow('Canny Edge Detection', canny_edge)

# Find contours based on Edges
contours, new = cv2.findContours(canny_edge.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
contours = sorted(contours, key = cv2.contourArea, reverse = True)[:150]

# Initialize license plate contour and x, y, w, h coordinates
contour_with_license_plate = None
license_plate = None
x = None
y = None
w = None
h = None 

# Find the contouur with 4 potential corners and create ROI around it
for contour in contours:
    # Find Perimeter of contour and it should be a closed contour
    perimeter = cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, 0.01875 * perimeter, True)
    print("approx: ", len(approx))
    if len(approx) == 4:
        contour_with_license_plate = approx
        x, y, w, h = cv2.boundingRect(contour)
        license_plate = gray_image[y:y+h, x:x+w]
        break

(thresh, license_plate) = cv2.threshold(license_plate, 127, 255, cv2.THRESH_BINARY)
cv2.imshow('License Plate', license_plate)

# Remove noise from the image before sending to Tesseract
license_plate = cv2.bilateralFilter(license_plate, 11, 17, 17)

# Text Recognition
text = pytesseract.image_to_string(license_plate, lang='eng')

# Draw License Plate and write the text
image = cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 3)
cv2.putText(image, text, (x-100, y-20), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

print("License Plate: ", text)
cv2.imshow('license_plate', image)
cv2.waitKey(0)