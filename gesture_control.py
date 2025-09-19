mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils
keyboard = Controller()

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lm_list = []
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                lm_list.append((int(lm.x * w), int(lm.y * h)))

            # Example: detect simple gestures
            if lm_list:
                # Thumb up → Play/Pause
                if lm_list[4][1] < lm_list[3][1]:
                    print("Play/Pause")

                # Index up → Next
                if lm_list[8][1] < lm_list[6][1]:
                    print("Next")

                # Two fingers → Previous
                if lm_list[12][1] < lm_list[10][1] and lm_list[8][1] < lm_list[6][1]:
                    print("Previous")

                # Fist → Stop
                if all(lm_list[i][1] > lm_list[i-2][1] for i in [8, 12, 16, 20]):
                    print("Stop")

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Gesture Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()