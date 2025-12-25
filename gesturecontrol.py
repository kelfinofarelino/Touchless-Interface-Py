import cv2
import mediapipe as mp

# Inisialisasi MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

# Fungsi untuk mendeteksi gesture
def detect_gesture(hand_landmarks):
    # Menghitung jumlah jari yang terangkat
    fingers = []

    # Jari telunjuk
    index_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
    index_finger_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_MCP]
    fingers.append(index_finger_tip.y < index_finger_mcp.y)

    # Jari tengah
    middle_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
    middle_finger_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
    fingers.append(middle_finger_tip.y < middle_finger_mcp.y)

    # Jari manis
    ring_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP]
    ring_finger_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_MCP]
    fingers.append(ring_finger_tip.y < ring_finger_mcp.y)

    # Jari kelingking
    pinky_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP]
    pinky_finger_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_MCP]
    fingers.append(pinky_finger_tip.y < pinky_finger_mcp.y)

    # Jempol
    thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
    thumb_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_MCP]
    fingers.append(thumb_tip.y < thumb_mcp.y)

    # Hitung jumlah jari yang terangkat
    num_fingers = sum(fingers)

    # Tentukan gesture berdasarkan jumlah jari yang terangkat
    if num_fingers == 5:
        return "Swipe Up"
    elif num_fingers == 1 and fingers[4]:  # Hanya jempol yang terangkat
        return "Swipe Down"
    elif num_fingers == 2 and fingers[0] and fingers[1]:  # Jari telunjuk dan tengah terangkat
        return "Swipe Right"
    elif num_fingers == 1 and fingers[0]:  # Hanya jari telunjuk yang terangkat
        return "Swipe Left"
    else:
        return "No Gesture"

# Fungsi untuk memilih webcam
def select_webcam():
    # Coba beberapa indeks webcam
    for i in range(5):  # Coba hingga 5 webcam
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"Webcam {i} ditemukan.")
            return cap
        cap.release()
    print("Tidak ada webcam yang ditemukan.")
    return None

# Mulai webcam
cap = select_webcam()
if cap is None:
    exit()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Balikkan frame
    frame = cv2.flip(frame, 1)

    # Konversi ke RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Deteksi tangan
    results = hands.process(rgb_frame)

    # Gambar hasil deteksi
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            gesture = detect_gesture(hand_landmarks)
            cv2.putText(frame, gesture, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Tampilkan frame
    cv2.imshow('Gesture Control', frame)

    # Keluar jika tombol 'q' ditekan
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Lepaskan webcam dan tutup jendela
cap.release()
cv2.destroyAllWindows()
