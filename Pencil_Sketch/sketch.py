import numpy as np
import imageio   #used to read images from files into numpy arrays
import scipy.ndimage   #provides image processing functions like gaussian blur
import cv2  #used to write/save the output image

img="we4.jpeg"

def rgb2gray(rgb):
    return np.dot(rgb[...,:3],[0.2989,0.5870,0.1140])
   # it is 2-dimesional array formula to convert image to gray scale image
   #An RGB image has 3 channels: Red, Green, Blue.
    '''Human eyes are more sensitive to green, less to blue, so weighted values are used.
    Formula used:
    Gray=0.2989R+0.5870G+0.1140B
    Code breakdown:
    rgb[..., :3] → selects the R, G, B channels
    np.dot() → performs dot product to compute grayscale value
    Output is a 2D array (grayscale image)'''

def dodge(front,back):
    final_sketch=front*255/(255-back)
    final_sketch[final_sketch>255]=255
    final_sketch[back==255]=255
    return final_sketch.astype('uint8')

    #This function creates the pencil sketch effect using dodge blending.
    '''
    final_sketch=front*255/(255-back):-
    front → blurred inverted image 
    back → original grayscale image
    This formula brightens edges and simulates pencil strokes.

    final_sketch[final_sketch>255]=255:-
    Pixel values should be between 0 and 255
    Any value exceeding 255 is set to 255 (white)

    final_sketch[back == 255] = 255:-
    If background pixel is completely white, result is set to white
    Prevents infinite or invalid values

    return final_sketch.astype('uint8'):-
    Converts values to 8-bit unsigned integers
    Required for saving image properly
    '''

ss=imageio.imread(img) #read the input image and store it as a numpy array having a shape like (height,width,3)
gray=rgb2gray(ss)
i=255-gray #Converts dark areas to light and vice versa. Inversion helps highlight edges in sketch effect
blur=scipy.ndimage.filters.gaussian_filter(i,sigma =6)
#Applies Gaussian blur to smooth the image. sigma = 15 → amount of blurring. Blurring softens transitions and mimics pencil shading
r=dodge(blur,gray)

cv2.imwrite('We.jpeg',r)