# Face Detection

This Python script uses the OpenCV library to perform real-time face detection on a video stream from the default camera.

## Installation

1. Install Python 3.x on your system.
2. Install the OpenCV library by running the following command:
   ```
   pip install opencv-python
   ```

## Usage

1. Save the `face_detection.py` file to your local machine.
2. Open a terminal or command prompt and navigate to the directory where the file is saved.
3. Run the script using the following command:
   ```
   python face_detection.py
   ```
4. The script will start the camera and display a window with the video stream. Detected faces will be highlighted with blue rectangles.
5. Press the 'q' key to exit the script.

## API

The script uses the following OpenCV functions:

- `cv2.CascadeClassifier()`: Loads a pre-trained face detection model.
- `cv2.VideoCapture()`: Initializes the camera and captures video frames.
- `cv2.cvtColor()`: Converts the image from BGR to grayscale.
- `cv2.detectMultiScale()`: Detects faces in the grayscale image.
- `cv2.rectangle()`: Draws rectangles around the detected faces.
- `cv2.imshow()`: Displays the processed video frame.
- `cv2.waitKey()`: Waits for a key press to exit the script.
- `cv2.destroyAllWindows()`: Closes all windows.

## Contributing

If you find any issues or have suggestions for improvements, please feel free to open a new issue or submit a pull request on the project's GitHub repository.

## License

This project is licensed under the [MIT License](LICENSE).

## Testing

To test the script, simply run it and verify that the camera is working and that faces are being detected correctly.
