from unittest import result

import cv2
from BlackjackAdvisor.BlackjackAdvisor import advisor, labelToCard
from PlayingCardsDetection.infer import detectCards, detectCardsLabeled
from camera import Camera

# Function to run the advisor on a single frame, returns the player and dealer totals and the recommended move
def run(frame):
		playerLabels, dealerLabels, labeledFrame = detectCardsLabeled(frame)
		midpoint = frame.shape[1] // 2
		cv2.line(labeledFrame, (midpoint, 0), (midpoint, frame.shape[0]), (255, 255, 255), 1)

		playerCard = [labelToCard(card) for card in playerLabels]
		dealerCard = [labelToCard(card) for card in dealerLabels]

		if playerCard == [] or dealerCard == []:
			cv2.putText(labeledFrame, "Player or Dealer Cards Not Detected", (50, 150), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)
			
		else:
			total, dealerTotal, move = advisor(playerCard, dealerCard[0])
			cv2.putText(labeledFrame, f"player: {total}  Dealer: {dealerTotal}  Move: {move}", (50, 150), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)

		cv2.imshow("Blackjack Advisor", labeledFrame)

		if playerCard == [] or dealerCard == []:
			return None
		return total, dealerTotal, move

running = True

# Main function to run the advisor in a loop and keep a live feed of the camera with labels running. 
# Press 'q' to quit the program.
def main() -> None:
	camera = Camera()
	print("Blackjack Advisor is Loading. Press 'q' to quit.")
	lastResult = None
	while True:
		result = run(camera.read())
		if result is not None and result != lastResult:
			total, dealerTotal, move = result
			print(f"Player: {total}  Dealer: {dealerTotal}  Move: {move}\r")

			lastResult = result

		if cv2.waitKey(1) == ord('q'):
			break

	camera.release()

if __name__ == "__main__":
	main()
	