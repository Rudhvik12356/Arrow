import cv2
import numpy as np

image = cv2.imread("openCV/sea.jpg")
grayscaleImage  = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurredImage = cv2.blur(grayscaleImage, (3,3))
dectectedCircles = cv2.HoughCircles(blurredImage, cv2.HOUGH_GRADIENT, 1, 20, param1 = 50, param2=30, minRadius=1,maxRadius=40)

if dectectedCircles is not None:
    dectectedCircles = np.uint16(np.around(dectectedCircles))
    for i in dectectedCircles[0,:  -1]:
        print(i)
        a,b,c = i[0],i[1],i[2]
        cv2.circle(image, (a,b), c, (0, 0, 255), 2)
        cv2.circle(image, (a,b), 1, (255, 0, 0), 4)
        cv2.imshow("Dectected Circles", image)
        cv2.waitKey(0)
else:
    print("No circle dectected")       