import cv2
import mediapipe as mp
import numpy as np
import time

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# Function to recognize hand gesture
def get_gesture(hand_landmarks):
    landmarks = hand_landmarks.landmark
    
    # Get coordinates of fingertips and other key landmarks
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    middle_tip = landmarks[12]
    ring_tip = landmarks[16]
    pinky_tip = landmarks[20]

    index_mcp = landmarks[5]
    
    # Simple gesture recognition logic
    # Check for Rock (all fingers closed)
    if (thumb_tip.y > index_mcp.y and
        index_tip.y > landmarks[6].y and
        middle_tip.y > landmarks[10].y and
        ring_tip.y > landmarks[14].y and
        pinky_tip.y > landmarks[18].y):
        return "Rock"

    # Check for Paper (all fingers open)
    if (index_tip.y < landmarks[6].y and
        middle_tip.y < landmarks[10].y and
        ring_tip.y < landmarks[14].y and
        pinky_tip.y < landmarks[18].y):
        return "Paper"

    # Check for Scissors (index and middle fingers open, others closed)
    if (index_tip.y < landmarks[6].y and
        middle_tip.y < landmarks[10].y and
        ring_tip.y > landmarks[14].y and
        pinky_tip.y > landmarks[18].y):
        return "Scissors"
        
    return None

# Function to determine the winner
def get_winner(gesture1, gesture2):
    if gesture1 == gesture2:
        return "Draw"
    
    if (gesture1 == "Rock" and gesture2 == "Scissors") or \
       (gesture1 == "Scissors" and gesture2 == "Paper") or \
       (gesture1 == "Paper" and gesture2 == "Rock"):
        return "Player 1 Wins"
    
    return "Player 2 Wins"

def main():
    cap = cv2.VideoCapture(0)
    
    player1_gesture = None
    player2_gesture = None
    winner = None
    
    player1_score = 0
    player2_score = 0
    
    last_gesture_time = time.time()

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        # Flip the image horizontally for a later selfie-view display
        image = cv2.flip(image, 1)
        
        # Get image dimensions
        h, w, _ = image.shape
        
        # Divide the screen into two frames
        mid_point = w // 2
        frame1 = image[:, :mid_point]
        frame2 = image[:, mid_point:]

        # Process each frame for hand detection
        results1 = hands.process(cv2.cvtColor(frame1, cv2.COLOR_BGR2RGB))
        results2 = hands.process(cv2.cvtColor(frame2, cv2.COLOR_BGR2RGB))

        # Get gestures for each player
        current_time = time.time()
        if current_time - last_gesture_time > 3:  # 3-second countdown
            if results1.multi_hand_landmarks:
                for hand_landmarks in results1.multi_hand_landmarks:
                    player1_gesture = get_gesture(hand_landmarks)
                    mp_drawing.draw_landmarks(frame1, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            if results2.multi_hand_landmarks:
                for hand_landmarks in results2.multi_hand_landmarks:
                    player2_gesture = get_gesture(hand_landmarks)
                    mp_drawing.draw_landmarks(frame2, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Determine winner and update scores
            if player1_gesture and player2_gesture:
                winner = get_winner(player1_gesture, player2_gesture)
                if winner == "Player 1 Wins":
                    player1_score += 1
                elif winner == "Player 2 Wins":
                    player2_score += 1
                
                last_gesture_time = current_time
        
        # Display gestures and winner
        cv2.putText(image, f"Player 1: {player1_gesture}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(image, f"Player 2: {player2_gesture}", (mid_point + 10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
        
        if winner:
            cv2.putText(image, f"Winner: {winner}", (w // 2 - 150, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        # Display scores
        cv2.putText(image, f"Score: {player1_score}", (10, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(image, f"Score: {player2_score}", (mid_point + 10, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)

        # Draw dividing line
        cv2.line(image, (mid_point, 0), (mid_point, h), (0, 255, 0), 2)

        # Display countdown
        countdown = 3 - int(current_time - last_gesture_time)
        if countdown > 0:
            cv2.putText(image, str(countdown), (w // 2 - 30, h // 2), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3, cv2.LINE_AA)
        else:
            player1_gesture = None
            player2_gesture = None
            winner = None

        # Show the image
        cv2.imshow('Rock Paper Scissors', image)

        if cv2.waitKey(5) & 0xFF == 27:  # Press 'ESC' to exit
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
