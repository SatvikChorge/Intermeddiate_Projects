import cv2
from pyzbar.pyzbar import decode

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    for code in decode(frame):
        qr_data = code.data.decode('utf-8')
        print("QR Detected:", qr_data)
        # store to DB or mark attendance here
    cv2.imshow("QR Scanner", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
