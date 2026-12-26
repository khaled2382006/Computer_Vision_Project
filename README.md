::: {align="center"}

✋ Hand Gesture Media Controller

Turn your webcam into a touch-free remote control for videos, music, and volume.

<p>

<img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python">{=html}
<img src="https://img.shields.io/badge/Computer%20Vision-MediaPipe-00A98F" alt="Computer Vision">{=html}
<img src="https://img.shields.io/badge/OpenCV-Real--time%20camera-5C3EE8?logo=opencv&logoColor=white" alt="OpenCV">{=html}
<img src="https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">{=html}
<img src="https://img.shields.io/badge/Platform-Windows%20(current%20implementation)-0078D4?logo=windows&logoColor=white" alt="Windows">{=html}

</p>

Control your media player using simple hand gestures --- no mouse or
keyboard required.

✨ Features · 🤟 Gesture Guide · ⚙️
Installation · 🚀 Run the Project
· 🧠 How It Works · 🧪
Evaluation
:::



📌 Table of Contents





🌟 About the Project



✨ Features



🤟 Gesture Guide



🖥️ Demo Workflow



🧰 Technologies Used



📁 Project Structure



⚙️ Installation





1. Install the prerequisites



2. Download the project



3. Create a virtual
environment



4. Install dependencies



🚀 Run the Project



🧠 How It Works



🧪 Collect Data and Evaluate
Recognition



🛠️ Troubleshooting



🌍 Operating System
Compatibility



🔐 Privacy Notes



🤝 Contributing



📄 License



🌟 About the Project

Hand Gesture Media Controller is a real-time Computer Vision
application that lets you control media playback and system volume with
your hand.

The project uses your computer's webcam to capture video. It then
detects your hand, identifies important points on it, recognizes the
gesture you are making, and performs the matching computer action.

In simple words:



Show your hand to the camera, make a supported gesture, and the
application turns it into a media command.

You do not need to understand Computer Vision to use the application.
Follow the installation steps below, start the camera, unlock gesture
control, and try the gesture guide.

🎯 Project goals





Make media control easier and more interactive.



Demonstrate real-time hand tracking with Computer Vision.



Recognize gestures using hand landmark geometry.



Reduce accidental commands using a lock mode, gesture stability
checks, and cooldowns.



Provide a visual interface showing the camera feed and current
application state.

✨ Features



  Feature                             What it does



  ✋ Real-time hand tracking          Detects one hand and tracks its 21
                                      landmarks.

  🧭 Gesture recognition              Uses distances and positions
                                      between landmarks to identify
                                      gestures.

  🔒 Lock / Active mode               Prevents gestures from triggering
                                      commands until control is unlocked.

  ⏳ Stability checking               Requires a gesture to remain
                                      consistent across multiple frames
                                      before acting.

  🧊 Cooldowns                        Adds a short delay between repeated
                                      commands to reduce accidental
                                      triggers.

  🔊 Smooth volume control            Adjusts volume continuously using
                                      the distance between the thumb and
                                      index finger.

  📊 Live status                      Displays the detected gesture, lock
                                      state, and most recent action.

  🧪 Evaluation tools                 Collects camera images and
                                  evaluates recognition performance.



🤟 Gesture Guide

The following gestures are implemented in the application:



         Your hand             Gesture name        Computer action



             ☝️                **One finger        Switch between
                               (hold)**            Locked and Active
                                                   mode. Hold for
                                                   approximately **1.5
                                                   seconds** by
                                                   default.

             ✋                **Open palm**       Play / pause.

             👍                **Thumbs up**       Increase volume in
                                                   steps.

             👎                **Thumbs down**     Decrease volume in
                                                   steps.

             👌                **OK sign**         Mute / unmute.

             ✌️                **Two fingers**     Next track / video.

             🤟                **Three fingers**   Previous track /
                                                   video.

             🤏                **Thumb + index     Adjust volume
                               finger (L /         continuously by
                               pinch-style volume  moving the thumb
                               gesture)**          and index finger
                                                   closer together or
                                                   farther apart.





Important: Gesture commands are executed only when the application
is in ACTIVE mode. Start with the controls locked, then unlock
them using the one-finger hold gesture or the interface control.

Tips for better recognition





Keep your hand inside the camera frame.



Use enough light so the camera can see your fingers clearly.



Keep your palm visible and avoid covering your fingers.



Make each gesture clearly and hold it steady briefly.



If a gesture is not recognized, move your hand slightly and try
again.



Only one hand is configured for detection at a time.

🖥️ Demo Workflow

The normal workflow is:

flowchart TD
    A([Start the application]) --> B[Allow camera access]
    B --> C[Click Start]
    C --> D[Camera detects your hand]
    D --> E[Keep one finger raised to unlock]
    E --> F{Status is ACTIVE?}
    F -- No --> E
    F -- Yes --> G[Make a supported gesture]
    G --> H[Application checks gesture stability]
    H --> I[Recognize the gesture]
    I --> J[Send the matching media or volume command]
    J --> G
    G --> K[Click Stop when finished]

🧰 Technologies Used



  Technology                          Role in this project



  Python                          Main programming language.

  OpenCV                          Captures webcam frames, processes
                                      images, and draws hand landmarks.

  MediaPipe Tasks -- Hand           Detects the hand and returns 21
  Landmarker                        landmark points.

  Streamlit                       Builds the main interactive
                                      application interface (app.py).

  PyAutoGUI                       Sends keyboard and media-key
                                      commands to the computer.

  Pycaw + comtypes                Controls Windows system audio
                                      volume.

  scikit-learn                    Provides evaluation metrics and
                                      classification reports.

  Matplotlib                      Creates the confusion-matrix
                                      visualization.

  Flask                           Used by the alternative
                                      browser-based interface in gui.py
                                      (install separately if you want to
                                  run that interface).



What is a hand landmark?

MediaPipe represents a detected hand using 21 points. These points
describe important positions such as the wrist, finger joints, and
fingertips.

The application compares the positions and distances between these
points to understand whether fingers are extended, folded, or forming a
particular gesture.

📁 Project Structure

The repository is organized into the following main files and folders:

Computer_Vision_Project/
│
├── app.py                  # Main Streamlit application
├── gui.py                  # Alternative Flask/browser interface
├── gestures.py             # Hand geometry and gesture recognition logic
├── collect_data.py         # Collects gesture images from the webcam
├── evaluate.py             # Evaluates recognition on collected images
├── test_cam.py             # Camera test utility
│
├── hand_landmarker.task    # MediaPipe hand landmark model file
├── requirements.txt        # Python dependencies
├── run.bat                 # Windows launcher for the Streamlit app
│
├── artifacts/              # Supporting model/artifact files
├── assets/                 # Project assets
├── notebooks/              # Jupyter notebooks
├── results/                # Evaluation output (created/updated by evaluation)
│
├── .gitignore              # Files excluded from Git
└── README.md               # Project documentation

Main files explained





app.py --- The main application. It creates the Streamlit
page, opens the webcam, runs hand detection, manages the lock state,
and sends media/volume commands.



gestures.py --- Contains the reusable gesture-recognition
functions. It calculates distances between landmarks, checks finger
positions, and returns a gesture label.



gui.py --- An alternative browser-based interface built with
Flask. It includes a live camera view, hand skeleton, volume
display, recent actions, and controls.



collect_data.py --- Captures example images for a set of
gesture labels and saves them under dataset/.



evaluate.py --- Reads images from dataset/, applies simple
image variations, evaluates the recognizer, and writes metrics and a
confusion matrix into results/.



requirements.txt --- Lists the Python packages used by the
project.



hand_landmarker.task --- The MediaPipe hand-landmark model
asset. The main app can download it automatically if it is missing
and an internet connection is available.

⚙️ Installation

⚠️ Read this before installing

The current implementation is Windows-specific for system-volume
control and some camera/window operations. The main application imports
pycaw and comtypes, uses Windows APIs, and opens the camera with the
Windows DirectShow backend.

Therefore:





Windows: Follow the full setup and run instructions below.



macOS / Linux: You can clone the repository and create a Python
environment, but the current application is not yet confirmed to
run on these systems. Installing the packages alone does not make
Windows-specific audio and camera code cross-platform. See
Operating System Compatibility.

1. Install the prerequisites

Before you begin, you need:





Python 3.9 or newer. A Python 3.10--3.12 environment is a

sensible starting point for compatibility with the computer-vision
  packages.



Git, to download the project from GitHub.



A working webcam.



An internet connection for installing packages and, if needed,

downloading the MediaPipe model.

Check that Python and Git are available:

python --version
git --version

On some Windows installations, use py --version if python is not
recognized.

Helpful official installation pages:





Python



Git

2. Download the project

Open Terminal (macOS/Linux) or PowerShell / Command Prompt (Windows),
then run:

git clone https://github.com/khaled2382006/Computer_Vision_Project.git
cd Computer_Vision_Project

This creates a folder named Computer_Vision_Project and moves the
terminal into it.

If you do not have Git: open the repository on GitHub, choose Code
→ Download ZIP, extract the ZIP file, and open a terminal inside the
extracted Computer_Vision_Project folder. You can skip the git clone
command.

3. Create a virtual environment

A virtual environment keeps this project's Python packages separate from
other Python projects on your computer.

Choose the commands for your operating system.

<details>

<summary>

🪟 Windows --- PowerShell

</summary>

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

If PowerShell blocks activation, run this command in the same terminal,
then activate again:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1

</details>

<details>

<summary>

🪟 Windows --- Command Prompt (CMD)

</summary>

py -3.11 -m venv .venv
.venv\Scripts\activate.bat

</details>

<details>

<summary>

🍎 macOS

</summary>

python3 -m venv .venv
source .venv/bin/activate

</details>

<details>

<summary>

🐧 Linux

</summary>

python3 -m venv .venv
source .venv/bin/activate

If the venv module is missing on a Debian/Ubuntu-based distribution,
install it with:

sudo apt update
sudo apt install python3-venv

</details>

When the environment is active, you will usually see (.venv) at the
beginning of your terminal prompt.

4. Install dependencies

First upgrade pip:

python -m pip install --upgrade pip

Windows --- install the repository requirements:

python -m pip install -r requirements.txt

macOS / Linux --- install the portable Python packages only:

python -m pip install streamlit mediapipe opencv-python pyautogui scikit-learn matplotlib "pillow<13"

The macOS/Linux command intentionally does not install the Windows-only
audio packages. The application itself still needs code changes for
native volume control and platform-specific camera/window handling
before it can run fully on those systems.

Optional --- install Flask for the alternative gui.py interface
(Windows):

python -m pip install flask



Keep the virtual environment activated whenever you install packages
or run the project.

🚀 Run the Project

Option A --- Main Streamlit application (recommended)

Make sure your virtual environment is active and that your terminal is
inside the project folder.

Run:

streamlit run app.py

Streamlit normally opens the application in your default browser. If it
does not, the terminal prints a local address --- copy that address into
your browser.

Using the application:





Open the app in your browser.



Use the sidebar and click Start.



Allow camera access if your browser or operating system asks.



Keep one finger raised for about 1.5 seconds to switch from

LOCKED to ACTIVE, or use the unlock button in the interface.



Make one of the supported gestures.



Click Stop in the sidebar when you are finished.

Option B --- Windows batch launcher

On Windows, you can also double-click run.bat.

Or run it from Command Prompt:

run.bat

The batch file launches the Streamlit application. Make sure the
project's dependencies are installed in the Python environment used by
that terminal.

Option C --- Alternative browser-based GUI

The repository also contains a Flask interface in gui.py. On Windows,
after installing the project requirements and Flask, run:

python gui.py

Then open the local address printed by Flask in your browser (the
current script uses its Flask development server).



The Flask interface also uses Windows-specific audio and system APIs.
It is not a cross-platform alternative in the current version.

Stop the application





In the Streamlit interface, click Stop in the sidebar.



In a terminal running the application, press Ctrl + C to stop
the server/process.

🧠 How It Works

The application follows a real-time Computer Vision pipeline:

flowchart LR
    A[Webcam] --> B[OpenCV frame capture]
    B --> C[MediaPipe Hand Landmarker]
    C --> D[21 hand landmarks]
    D --> E[Geometry and finger checks]
    E --> F[Gesture recognition]
    F --> G[Stability and lock checks]
    G --> H[Media key or volume command]
    H --> I[Computer / media player]

Step-by-step explanation





Capture: OpenCV reads an image frame from the webcam.



Prepare: The frame is converted into the color format expected

by MediaPipe.



Detect: MediaPipe finds the hand and returns 21 landmark points.



Measure: The functions in gestures.py calculate distances

between important points, such as fingertips, finger joints, and the
  wrist.



Recognize: The geometry rules classify the hand pose into a

gesture label such as OPEN PALM, TWO FINGERS, or VOLUME MODE.



Stabilize: The application checks that the same gesture appears

across consecutive frames. This helps reduce accidental triggers
  caused by momentary detection changes.



Check control mode: Commands are allowed only while the

controller is ACTIVE.



Execute: PyAutoGUI sends media keys, while Pycaw controls

Windows system volume.

Is this a trained AI model?

The current gesture classifier in gestures.py is rule-based. It
uses geometric measurements and conditions on the MediaPipe landmarks
rather than training a separate gesture-classification model in this
repository.

MediaPipe's pre-trained Hand Landmarker model is used to locate the
hand. The project's own gesture labels are then determined by the
geometry rules.

🧪 Collect Data and Evaluate Recognition

The repository includes optional tools for collecting example images and
evaluating the current rule-based recognizer.

1. Collect gesture images

Run:

python collect_data.py

The script creates a dataset/ folder with a subfolder for each gesture
class.

How to use it:





The script displays the current gesture label.



Put that gesture in front of the webcam.



Press SPACE to start capturing images for that label.



It collects 30 images for each gesture.



Press Q to quit the collection window.

The labels currently included are:





OPEN PALM



CLOSED FIST



ONE FINGER



TWO FINGERS



THREE FINGERS



THUMBS UP



THUMBS DOWN



OK SIGN



VOLUME MODE



The collection script uses an OpenCV camera backend configured for
Windows. Camera backend settings may need to be adapted on
macOS/Linux.

2. Evaluate gesture recognition

After collecting images, run:

python evaluate.py

The evaluation script:





Reads images from dataset/<GESTURE NAME>/.



Resizes and lightly blurs images.



Tests the original image plus rotated, darker, and brighter
variations.



Runs hand detection and predicts a gesture for each image.



Prints accuracy and a classification report.



Saves evaluation output under results/.

Expected output files:

results/
├── metrics.txt
└── confusion_matrix.png

What do the evaluation terms mean?





Accuracy: The proportion of all tested images that received the
correct label.



Precision: When the system predicts a gesture, how often that
prediction is correct.



Recall: How many examples of a gesture the system successfully
identifies.



F1-score: A combined measure of precision and recall.



Confusion matrix: A table/visualization showing which gesture
labels are correctly or incorrectly predicted.



Evaluation depends on the images you collect, lighting, camera
quality, hand position, and the number of usable samples. Results from
one computer or dataset are not a guarantee of the same performance
elsewhere.

🛠️ Troubleshooting



  Problem                             Things to try



  python is not recognized          On Windows, try py --version and use py
                                      instead of python when creating the
                                      environment. Make sure Python is installed
                                      and added to PATH.

  git is not recognized             Install Git, reopen the terminal, and check
                                      git --version. You can also download the
                                      repository as a ZIP.

  No module named ...               Activate .venv and run
                                      python -m pip install -r requirements.txt
                                      again on Windows.

  Camera does not open                Close other applications using the webcam,
                                      check operating-system camera permissions,
                                      and reconnect the camera if it is external.

  MediaPipe model download fails      Check your internet connection. The app
                                      downloads hand_landmarker.task
                                      automatically when it is missing.

  Gestures trigger unexpectedly       Improve lighting, keep your hand visible,
                                      hold the gesture steadily, and increase the
                                      Gesture Smoothness setting.

  Media keys do not affect the player Make sure the media player supports system
                                      media keys and is not blocking them.
                                      YouTube-specific shortcuts depend on the
                                      active window detection.

  Volume does not change              The current volume implementation uses
                                      Windows audio APIs. Confirm that Windows
                                      audio devices are available and that the app
                                      is running on Windows.

  PowerShell blocks environment       Use the process-scoped execution-policy
  activation                          command shown in the Windows setup section,
                                      or use Command Prompt activation.

  ModuleNotFoundError: flask when   Activate .venv, then run
  running gui.py                    python -m pip install flask.

🔁 Start from a clean terminal

If something goes wrong, open a new terminal and run these commands from
the project folder:

Windows PowerShell:

.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py

macOS / Linux (dependency installation only; application portability
work is still required):

source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install streamlit mediapipe opencv-python pyautogui scikit-learn matplotlib "pillow<13"

🌍 Operating System Compatibility



  Operating    Clone repository    Install portable     Run the current
  system                               packages            complete
                                                          application



  🪟 Windows          ✅                  ✅              ✅ Intended
                                                           platform

  🍎 macOS            ✅                  ✅           ⚠️ Not currently
                                                           supported

  🐧 Linux            ✅                  ✅           ⚠️ Not currently
                                                       supported



Why are macOS and Linux not fully supported yet?

The current source code contains Windows-specific components, including:





pycaw and comtypes for Windows system audio control.



ctypes.windll for reading the active Windows window title.



cv2.CAP_DSHOW for selecting the Windows camera backend.

To support macOS and Linux properly, these parts need platform-specific
alternatives, plus testing on each operating system. The project is
therefore easy to clone on all three operating systems, but the
current full application is designed for Windows.

🔐 Privacy Notes





The application processes webcam frames locally through the Python
application.



The current code does not include a feature for uploading camera
frames to a project-owned cloud service.



The data-collection script saves images locally in the dataset/
directory.



Review the source code and your operating-system/browser camera
permissions before use.



Be respectful of other people's privacy when using a camera.

🤝 Contributing

Contributions and suggestions are welcome!

If you want to improve the project:





Fork the repository on GitHub.



Create a new branch for your change.



Make your changes and test them.



Commit your work with a clear message.



Open a Pull Request describing what you changed.

Example commands:

git checkout -b feature/my-improvement
git add .
git commit -m "Add my improvement"
git push origin feature/my-improvement

Some ideas for future improvements:





🌍 Add native volume control for macOS and Linux.



✋ Support detecting more than one hand.



🧠 Explore a trained gesture classifier using collected landmark
data.



📷 Improve recognition under different lighting conditions and hand
orientations.



🧪 Add automated tests for gesture-recognition rules.



📦 Pin and test dependency versions for more reproducible
installation.

📄 License

No license file was visible in the repository when this README was
prepared. Unless a license is added, users should not assume that the
source code is available for unrestricted reuse, modification, or
redistribution.

If you are the repository owner, consider adding a LICENSE file and
choosing a license that matches how you want others to use the project.



::: {align="center"}

⭐ If you find this project interesting, consider giving the repository a star!

Built with Python, Computer Vision, and a little hand magic. ✋

⬆ Back to top
:::
