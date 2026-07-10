from pyzbar.pyzbar import decode
import cv2


def scan(image):

    img=cv2.imread(image)

    data=decode(img)


    for qr in data:

        return qr.data.decode()


    return "No QR Found"
