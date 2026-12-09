Wabash College CS-400 Senior Capstone. A real-time blackjack advisor that uses a webcam and a
YOLOv8 object-detection model to recognize the player's and dealer's cards, then recommends the
best move based on basic strategy for a single deck.

<!-- screenshot of project working & accuracy graph --!>

## Features
- Live webcam card detection (52 classes) with YOLOv8
- Player/dealer seperation: left half of image is player, right half is dealer
- Basic-strategy recommendations: Hit, Stand, Double, Split, plus blackjack and bust detection
- Handles soft totals (Aces counted as 1 or 11)

## How It Works
1. 'camera.py' opens showing user live feed at 1280x720
2. 'camera.py' returns frames.
3. 'PlayingCardsDetection/infer.py' runs the trained YOLOv8 model and splits detections by screen side.
4. 'BlackjackAdvisor/BlackjackAdvisor.py' computes hand totals and the recommended move.
5. 'app.py' draws the labels and the recommendation on the live feed for the user. 

## Project Structure 

## Requirements (as of 12/26)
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
powershell - python app.py
- Place player cards on left half of frame, dealer cards on right half of frame. 
- The recommended move appears on the user screen and in the terminal.
- To close press 'q' instruction also given in terminal at startup

## Retraining Mocel
1. Install label studio (in separate environmentt to avoid dependency conflicts)
2. Start label studio - 
    powershell - 
        $env:LABEL_STUDIO_BASE_DATA_DIR = "$PWD\mydata"
        label-studio start
3. Open http://localhost:8080, create an **Object Detection with Bounding Boxes** project, and add the 52 labels exactly as listed in `PlayingCardsDetection/data_config/playing_cards.yaml` (e.g. `10C`, `AS`, `QH`).
4. Upload photos of cards, draw labels.
5. Copy access token, then export: 
    powershell - 
            $env:LABEL_STUDIO_TOKEN = "<token>"
            python PlayingCardsDetection\export_dataset.py <project_id>

## Limitations
- BlackjackAdvisor assumes a single deck is being used
- Detection accuracy is dependent on lighting and camera angle

## Authors
- Brock Schall - Designer & developer
- Lucas Frejenal - Object detection trainer & training data creater

# Acknowledgments
- Base YOLOv8 Playing Cards Detection Folder [PD-Mera](https://github.com/PD-Mera/Playing-Cards-Detection)
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- Playing card dataset: [Roboflow – Augmented Startups](https://universe.roboflow.com/augmented-startups/playing-cards-ow27d)
- [Label Studio](https://labelstud.io/)
