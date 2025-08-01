import cv2
scale=50



img=cv2.imread('./py.webp',cv2.IMREAD_UNCHANGED)
new_width=int(img.shape[1]*scale/100)
new_height=int(img.shape[0]*scale/100)

din=(new_width,new_height)
resize=cv2.resize(img,din)

cv2.imwrite('new_image.png',resize)
cv2.imshow('my image',resize)
cv2.waitKey(0)
