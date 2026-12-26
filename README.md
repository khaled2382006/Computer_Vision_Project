✋ Hand Gesture Media Controller
<p align="center">
  <strong>🎮 Control media using your hand and webcam!</strong>
</p>Welcome to Hand Gesture Media Controller!

This project allows you to control media playback and computer volume using simple hand gestures. It uses your webcam to detect your hand and recognize your gestures in real time.

Don't worry if you're new to Python, Computer Vision, or GitHub — just follow the steps below! 😊
📌 1. What Does This Project Do?
The application uses your webcam to recognize hand gestures and perform actions on your computer.

For example:
- ✋ Open your palm to play or pause.
- 👍 Raise your thumb to increase the volume.
- 👎 Lower your thumb to decrease the volume.
- ✌️ Show two fingers to go to the next track.
- ☝️ Hold one finger to lock or unlock the controls.
Important: The controls work only when the application status is ACTIVE.
🤟 2. Supported Hand Gestures
Gesture	Action
☝️ Index finger (hold for 1.5 seconds)	Lock / Unlock controls
✋ Open palm	Play / Pause
👍 Thumbs up	Increase volume
👎 Thumbs down	Decrease volume
🤏 Thumb + index finger (L shape)	Control volume continuously
👌 OK sign	Mute
✌️ Two fingers	Next track
🤟 Three fingers	Previous track
💡 Tip: Keep your hand visible, use good lighting, and hold each gesture steadily for better recognition.
📌 3. Prerequisites
Before starting, make sure you have these tools:
Tool	Purpose
🐍 Python 3.9 or newer	Run the project
🌿 Git	Download the project from GitHub
📷 Webcam	Detect your hand
Download links:
- 🐍 Download Python
- 🌿 Download Git
⚠️ Important: The current application is designed for Windows. You can download and install the project on macOS and Linux, but the complete application will not run there without changes to the Windows-specific camera and audio code.

📥 4. Download the Project
Open your terminal:
- Windows: PowerShell or Command Prompt.
- macOS: Terminal.
- Linux: Terminal.
Copy and run these commands:
git clone https://github.com/khaled2382006/Computer_Vision_Project.git
cd Computer_Vision_Project
🎉 Great! The project is now on your computer.
🛠️ 5. Create a Virtual Environment
A Virtual Environment keeps this project's Python libraries separate from other projects on your computer.

Choose the commands for your operating system.
🪟 Windows
py -m venv .venv
🍎 macOS / 🐧 Linux
python3 -m venv .venv
⚡ 6. Activate the Virtual Environment
After creating it, activate the environment.
🪟 Windows — PowerShell
.venv\Scripts\Activate.ps1
If PowerShell does not allow activation, run:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
🪟 Windows — Command Prompt (CMD)
.venv\Scripts\activate.bat
🍎 macOS / 🐧 Linux
source .venv/bin/activate
✅ How do you know it worked?

You should see (.venv) at the beginning of your terminal line.
📦 7. Install the Project Libraries
First, upgrade pip:
python -m pip install --upgrade pip
Then install all required libraries:
python -m pip install -r requirements.txt
⏳ Wait until the installation finishes. It may take a few minutes.

The requirements.txt file contains all the libraries needed by the project, including:
- OpenCV: Captures images from your webcam.
- MediaPipe: Detects your hand and its 21 landmarks.
- Streamlit: Displays the application interface.
- PyAutoGUI: Sends media-control keyboard commands.
- Pycaw: Controls Windows system volume.
🚀 8. Run the Project
Make sure your virtual environment is activated and your terminal is inside the project folder.

Run:
streamlit run app.py
Your browser should open the application automatically.
🎮 How to Use the Application
1. Open the application in your browser.
2. Click Start from the sidebar.
3. Make sure your webcam is working.
4. Hold one index finger for about 1.5 seconds to unlock the controls.
5. When the status becomes ACTIVE, start using the gestures.
6. Click Stop when you finish.
🎉 That's it! Enjoy controlling your media with your hand.
Alternative Way to Run on Windows
You can also run the application using the included batch file:
run.bat
🧠 9. How Does It Work?
You do not need to know Computer Vision to use this project, but here is a simple explanation:
1. 📷 Webcam: Captures your hand.
2. 👁️ OpenCV: Reads the camera frames.
3. ✋ MediaPipe: Detects 21 important points on your hand.
4. 🧮 Gesture Recognition: Checks finger positions and distances to recognize your gesture.
5. 🎮 Computer Control: Executes the matching action, such as play/pause or volume control.
Is the gesture recognition trained with AI?

The project uses MediaPipe's hand-detection model to find hand landmarks. The gesture recognition in gestures.py is rule-based: it uses the positions and distances of those landmarks to identify gestures. It does not train a separate gesture-classification model.
🧪 10. Collect Data and Test Recognition (Optional)
The project includes two additional scripts.
Collect hand gesture images
Run:
python collect_data.py
- Show the requested gesture to your webcam.
- Press SPACE to start collecting images.
- The script collects images for the different gesture classes.
- Press Q to quit.
Evaluate gesture recognition
After collecting images, run:
python evaluate.py
The script tests the collected images and displays evaluation results. The results are saved in the results/ folder.
📁 11. Project Files
File / Folder	What is it for?
app.py	Main Streamlit application
gestures.py	Recognizes hand gestures
gui.py	Alternative Flask-based interface
collect_data.py	Collects gesture images
evaluate.py	Tests gesture recognition
test_cam.py	Checks the webcam
hand_landmarker.task	MediaPipe hand detection model
requirements.txt	Required Python libraries
run.bat	Windows application launcher
artifacts/	Supporting project files
assets/	Project assets
notebooks/	Jupyter notebooks
results/	Evaluation results
🧰 12. Troubleshooting
Here are some common problems and how to solve them.
❌ Python is not recognized
Make sure Python is installed correctly.

On Windows, try:
py --version
On macOS / Linux, try:
python3 --version
❌ Requirements file not found
Make sure you are inside the project folder:
cd Computer_Vision_Project
Then install the libraries again:
python -m pip install -r requirements.txt
❌ Virtual environment activation failed
Make sure you created .venv successfully and use the activation command for your operating system from Step 6.
❌ Camera is not working
- Make sure your webcam is connected.
- Close other applications that may be using the camera.
- Allow camera access in your Windows privacy settings.
- Try running the camera test:
python test_cam.py
❌ A Python library is missing
Activate your virtual environment and run:
python -m pip install -r requirements.txt
❌ Volume control is not working
The current volume-control implementation uses Windows audio tools. Make sure you are running the project on Windows.
💡 13. Important Notes
- ✅ Activate your virtual environment before running the project.
- ✅ Use good lighting for better hand detection.
- ✅ Keep your hand inside the camera frame.
- ✅ The application currently supports Windows only.
- ❌ Do not delete hand_landmarker.task.
- ❌ Do not upload your .venv folder to GitHub.
<p align="center">
  <strong>🎉 You're All Set!</strong>
  <br>
  Your hand is now your remote control.
  <br>
  Happy Coding! 💻✋
</p><p align="center">
  <a href="https://github.com/khaled2382006/Computer_Vision_Project">⭐ Visit the GitHub Repository</a>
</p>
