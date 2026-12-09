# Real-time Blackjack Advisor Using YOLOv8 Image Detection on Playing Cards
Wabash College CS-400 Senior Capstone. A real-time blackjack advisor that uses a webcam and a
YOLOv8 object-detection model to recognize the player's and dealer's cards, then recommends the
best move based on basic strategy for a single deck. 

<p>
  <img src="images/Example.png" alt="Example Image" width="48%">
  <img src="images/BestptResults.png" alt="Best.pt Results Graphs" width="48%">
</p>

## Features
- Live webcam card detection (52 classes) with YOLOv8
- Player/dealer separation: left half of image is player, right half is dealer
- Basic-strategy recommendations: Hit, Stand, Double, Split, plus blackjack and bust detection
- Handles soft totals (Aces counted as 1 or 11)

## How It Works
1. `camera.py` opens showing user live feed at 1280x720 and returns frames to `app.py`
2. `PlayingCardsDetection/infer.py` runs the trained YOLOv8 model and splits detections by screen side.
3. `BlackjackAdvisor/BlackjackAdvisor.py` computes hand totals and the recommended move.
4. `app.py` draws the labels and the recommendation on the live feed for the user. 

## Project Structure 
```
├── app.py                         # Entry point
├── camera.py                      # Webcam wrapper
├── BlackjackAdvisor/
│   └── BlackjackAdvisor.py        # Strategy logic
├── PlayingCardsDetection/
│   ├── infer.py                   # Model inference
│   ├── train.py                   # Training script
│   ├── export_dataset.py          # Label Studio -> YOLO dataset
│   ├── data_config/playing_cards.yaml
│   └── runs/playing_cards/weights/best.pt   # Trained model
└── requirements.txt
```

## Requirements (as of December 2026)
- Windows 10/11 (camera uses DirectShow to help frame rate)
- Python 3.12
- Camera
- For heavy training dedicated GPU recommended

## Installation
```powershell
git clone https://github.com/SCHABI22/CS-400-Capstone.git
cd CS-400-Capstone
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage
```powershell - python app.py```
- Place player cards on left half of frame, dealer cards on right half of frame. 
- The recommended move appears on the user screen and in the terminal.
- Press 'q' to quit (this also shown in the terminal at startup)

## Retraining Model
1. Install label studio (in separate environment to avoid dependency conflicts)
2. Start label studio - 
    '''powershell - 
        $env:LABEL_STUDIO_BASE_DATA_DIR = "$PWD\mydata"
        label-studio start'''
3. Open http://localhost:8080, create an **Object Detection with Bounding Boxes** project, and add the 52 labels exactly as listed in `PlayingCardsDetection/data_config/playing_cards.yaml` (e.g. `10C`, `AS`, `QH`).
4. Upload photos of cards, draw labels.
5. Copy access token, then export: 
    ```powershell - 
            $env:LABEL_STUDIO_TOKEN = "<token>"
            python PlayingCardsDetection\export_dataset.py <project_id>```
6. To run new training data ```python PlayingCardsDetection\train.py```
7. New weights are saved to `PlayingCardsDetection/runs/retrain/weights/best.pt` (each run creates a new retrain file: retrain2, retrain3, ...). Update the WEIGHTS path on line 4 of PLayingCardsDetection/infer.py.


## Limitations
- BlackjackAdvisor assumes a single deck is being used
- Camera must be in center of playing field and player and dealer cards have to be on their respctive sides 
- Advisor only uses basic strategy (no card counting or other player moves such as insurance and surrender)
- Detection accuracy is dependent on lighting and camera angle
- Windows only as written: the camera uses DirectShow. To run on Mac/Linux remove (`cv2.CAP_DSHOW`) in camera.py line 6. (Note this may slow both start time and frame rate.)

## Authors
- Brock Schall - Designer & developer
- Lucas Frejenal - Object detection trainer & training data creator

## Acknowledgments
- Base YOLOv8 Playing Cards Detection Folder [PD-Mera](https://github.com/PD-Mera/Playing-Cards-Detection)
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- Playing card dataset: [Roboflow – Augmented Startups](https://universe.roboflow.com/augmented-startups/playing-cards-ow27d)
- [Label Studio](https://labelstud.io/)
