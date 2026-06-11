import cv2
import numpy as np

def Tint(image, ftype):
    img = image.copy()
    if ftype == 'Red Tint':
        img[:,:,1] = img[:,:,0] = 0
    elif ftype == 'Green Tint':
        img[:,:,0] = img[:,:,2] = 0
    elif ftype == 'Blue Tint':
        img[:,:,1] = img[:,:,2] = 0
    elif ftype == 'sobel':
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
        sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
        img = cv2.magnitude(sx, sy)
        sob = cv2.bitwise_or(sx.astype(np.uint8), sy.astype(np.uint8))
        img = cv2.cvtColor(sob, cv2.COLOR_GRAY2BGR)
    elif ftype == 'Canny':
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        can = cv2.Canny(gray, 100, 200)
        img = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR)
    elif ftype == 'cartoon':
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        color = cv2.bilateralFilter(image, 9, 250, 250)
        img = cv2.bitwise_and(color, color, mask=edges)
    return img

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERR: COULD NOT OPEN CAMERA")
        return

    ftype = "original"
    print("Press 'r' for Red Tint, 'g' for Green Tint, 'b' for Blue Tint, 's' for Sobel, 'c' for Canny, 'a' for Cartoon, and 'q' for Quit")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        out = Tint(frame, ftype)
        cv2.imshow("Filter", out)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('r'):
            ftype = 'Red Tint'
        if key == ord('g'):
            ftype = 'Green Tint'
        if key == ord('b'):
            ftype = 'Blue Tint'
        if key == ord('s'):
            ftype = 'sobel'
        if key == ord('c'):
            ftype = 'Canny'
        if key == ord('a'):
            ftype = 'cartoon'
        if key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":    
    main()