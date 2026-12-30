import cv2

img = cv2.imread('../images/parrot.png')

cv2.imshow('Parrot', img)

while True:
    
    cv2.imshow("Parrot", img)
    
    if cv2.waitKey(1) & 0xFF == 27:
        break
    
cv2.destroyAllWindows()