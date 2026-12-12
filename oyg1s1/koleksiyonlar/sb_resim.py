import numpy as np
import cv2

r=(0,0,255)
g=(0,255,0)
b=(255,0,0)
d=(189,67,73)
resim=cv2.imread("./koleksiyonlar/kedi.jpg")
l=[[0,255,0,255],[0,255,0,0],[0,200,125,80],[0,200,100,0]]
lr=[[b,d,r,r],[d,g,d,g],[r,g,b,d],[d,b,g,r]]
res_gri=np.array(l,dtype=np.uint8)
res_renk=np.array(lr,dtype=np.uint8)

cv2.imshow("bir",res_gri)
cv2.imshow("iki",res_renk)
cv2.imshow("res",resim)
cv2.waitKey(0)