# Rock Paper Scissors with Camera

This is a Python application that allows two players to play Rock, Paper, Scissors using their webcam. The game utilizes computer vision to detect hand gestures, divides the screen for each player, determines the winner of each round, and keeps track of the score.

## Features

*   **Webcam Integration:** Uses your default webcam for live video input.
*   **Two-Player Mode:** Divides the screen into two halves, one for each player.
*   **Hand Gesture Recognition:** Detects "Rock", "Paper", and "Scissors" gestures using the MediaPipe library.
*   **Game Logic:** Implements the classic Rock, Paper, Scissors rules to determine round winners.
*   **Score Tracking:** Keeps a running score for both players.
*   **Visual Feedback:** Displays detected gestures, round winner, and current scores directly on the video feed.
*   **Countdown:** A 3-second countdown before each round to prepare players.

## Prerequisites

Before running the application, ensure you have the following installed:

*   **Python:** Versions 3.9, 3.10, 3.11, or 3.12.
    *   **IMPORTANT:** This project is **NOT compatible with Python 3.13** due to current limitations with the `mediapipe` library. If you are using Python 3.13, please consider using a virtual environment with a compatible Python version (e.g., using `pyenv` or `conda`).
*   **pip:** Python package installer (usually comes with Python).

## Installation

1.  **Save the files:** Ensure you have `rock_paper_scissors.py` and `requirements.txt` in the same directory.
2.  **Install dependencies:** Open your terminal or command prompt, navigate to the directory where you saved the files, and run the following command:

    ```bash
    pip install -r requirements.txt
    ```

    *   If you encounter issues with `mediapipe` installation, double-check your Python version.

## How to Run

After installing the dependencies, you can run the game by executing the Python script:

```bash
python rock_paper_scissors.py
```

## Usage

1.  Once the application starts, your webcam feed will appear.
2.  Two players should position themselves so their hands are visible in their respective halves of the screen.
3.  A 3-second countdown will appear. On "Go" (or when the countdown disappears), both players should show their chosen gesture (Rock, Paper, or Scissors).
4.  The application will attempt to detect the gestures, declare a winner, and update the scores.
5.  The game will automatically reset for the next round after a short delay.
6.  To exit the game, press the `ESC` key.

## Troubleshooting

*   **`mediapipe` installation error:** If you see an error like `ERROR: No matching distribution found for mediapipe`, it's most likely because you are using Python 3.13. Please switch to a compatible Python version (3.9-3.12).
*   **Webcam not found:** Ensure your webcam is properly connected and not in use by another application. You might need to grant camera permissions to your terminal or IDE.
*   **Poor gesture recognition:**
    *   Ensure good lighting conditions.
    *   Keep your hand clearly visible within the frame.
    *   Try to make distinct "Rock", "Paper", and "Scissors" shapes.
    *   Avoid rapid movements.

Enjoy the game!
