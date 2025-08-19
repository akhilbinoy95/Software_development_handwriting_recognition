import numpy as np
import cv2 as cv
import os

class ImagePreprocess:
      def __init__(self,image):
            self.image = image

      def dilate_Image(image):
            threshold1 = 200
            threshold2 = 200
            kenrel = np.ones((5,5))
            grayImage = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
            blurrImage = cv.GaussianBlur(grayImage, (7,7),0)
            cannyImage = cv.Canny(blurrImage,threshold1,threshold2)
            dilateImage = cv.dilate(cannyImage,kenrel, iterations=1)
            return dilateImage
      
      def get_Contours(dilateImage):

            contours = cv.findContours(dilateImage, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_NONE)
            contours= contours[0] if len(contours)== 2 else contours[1]
            contours= sorted(contours,key=lambda x: cv.boundingRect(x)[0])
            return contours
      
      def save_Contors(contours,image):
            for file in os.listdir('temp/') :
                  os.remove('temp/'+file)
            image_no =1
            for contour in contours:
                  x, y, w, h = cv.boundingRect(contour)
                  if h> 10 and w>10:
                    roi = image[y:y+h,x:x+w] 
                    Imagename= 'temp/roi'+str(image_no)+'.png'
                    cv.imwrite(Imagename, roi)
                    image_no +=1
                   