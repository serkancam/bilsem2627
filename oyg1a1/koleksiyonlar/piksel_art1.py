import numpy as np
import cv2

r=(0,0,255)
g=(0,255,0)
b=(255,0,0)

lt=[[0,0,0,0],[0,255,255,0],[0,0,0,0],[0,255,255,0]]
lt_r=[[r,r,g,b],[g,b,b,g],[r,g,g,g],[r,r,g,b]]
rs=np.array(lt,dtype=np.uint8)
rs_r=np.array(lt_r,dtype=np.uint8)

resim=cv2.imread("./koleksiyonlar/kedi.jpg")

cv2.imshow("win",rs)
cv2.imshow("winr",rs_r)
cv2.imshow("kedi",resim)
cv2.waitKey(0)


