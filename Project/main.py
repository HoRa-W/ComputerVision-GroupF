import cv2 as cv
import numpy as np
import math
import matplotlib.pyplot as plt

def read_img(path, gray=False):
    img = cv.imread(path) if gray == False else cv.imread(path, cv.IMREAD_GRAYSCALE)
    return img

def show_img(img):
    plt.imshow(img)
    plt.show()


path = "anhTest1.jpg"
img = read_img(path)
image_gray = read_img(path, gray=True)

def find_edge(img, sigma=0.33):
    # Using auto_canny technique to find the best edge that require to find vanishing point

    # img must be a gray picture
    img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    
    # reduce noise
    blurred = cv.GaussianBlur(img, (3, 3), 0)

    # auto_canny: 
    v = np.median(blurred)

    #---- Apply automatic Canny edge detection using the computed median----
    lower = int(max(0, (1.0 - sigma) * v))
    upper = int(min(255, (1.0 + sigma) * v))
    edged = cv.Canny(blurred, lower, upper) 

    return edged

img = cv.resize(img, (500, 500))
image_gray = cv.resize(image_gray, (500, 500))
edges = find_edge(img)

# Find set of strainght edge segments
def line_segment(img, edged):
  lines = cv.HoughLinesP(edges, 1, np.pi/180, 50, None, None, 50)
  return lines

lines = line_segment(img, edges)
if lines is not None:
    for x1, y1, x2, y2 in lines:     
        cv.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

# Display result
cv.imshow('Detected Lines', img)
cv.waitKey(0)
cv.destroyAllWindows()
cv.NEIGH_GRID()