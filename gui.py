"""Gesture Media Controller - GUI.   Run:  python gui.py"""
import ctypes
import os
import threading
import time
import urllib.request
import webbrowser
from ctypes import POINTER, cast

import comtypes
import cv2
import mediapipe as mp
import pyautogui
from comtypes import CLSCTX_ALL
from flask import Flask, Response, jsonify, request
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

from gestures import calculate_distance, count_fingers, detect_thumb, recognize_gesture_v2

pyautogui.FAILSAFE = False
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
             "hand_landmarker/float16/1/hand_landmarker.task")
LINKS = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8), (5, 9), (9, 10),
         (10, 11), (11, 12), (9, 13), (13, 14), (14, 15), (15, 16), (13, 17), (17, 18),
         (18, 19), (19, 20), (0, 17)]
# gesture: (media key, label, cooldown, fires once per hold)
ACTIONS = {
    "OPEN PALM": ("playpause", "Play / pause", 0.5, True),
    "THUMBS UP": ("volumeup", "Volume up", 0.3, False),
    "THUMBS DOWN": ("volumedown", "Volume down", 0.3, False),
    "OK SIGN": ("volumemute", "Mute / unmute", 0.5, True),
    "TWO FINGERS": ("nexttrack", "Next track", 0.5, True),
    "THREE FINGERS": ("prevtrack", "Previous track", 0.5, True),
}


def window_title():
    u = ctypes.windll.user32
    hwnd = u.GetForegroundWindow()
    buf = ctypes.create_unicode_buffer(u.GetWindowTextLengthW(hwnd) + 1)
    u.GetWindowTextW(hwnd, buf, len(buf))
    return buf.value.lower()


def youtube_active():
    return "youtube" in window_title()


def send(gesture):
    key = ACTIONS[gesture][0]
    pages = any(x in window_title() for x in ("powerpoint", "google slides", ".pdf", ".ppt"))
    if pages and not youtube_active() and gesture in ("TWO FINGERS", "THREE FINGERS"):
        pyautogui.press("right" if gesture == "TWO FINGERS" else "left")
    elif youtube_active() and gesture == "OPEN PALM":
        pyautogui.press("k")
    elif youtube_active() and gesture in ("TWO FINGERS", "THREE FINGERS"):
        pyautogui.hotkey("shift", "n" if gesture == "TWO FINGERS" else "p")
    else:
        pyautogui.press(key)


def load_volume():
    speakers = AudioUtilities.GetSpeakers()
    try:
        return speakers.EndpointVolume
    except AttributeError:
        iface = speakers.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        return cast(iface, POINTER(IAudioEndpointVolume))


def model_bytes():
    for p in (os.path.join(HERE, "hand_landmarker.task"),
              os.path.join(HERE, "artifacts", "hand_landmarker.task")):
        if os.path.exists(p):
            break
    else:
        p = os.path.join(HERE, "hand_landmarker.task")
        urllib.request.urlretrieve(MODEL_URL, p)
    with open(p, "rb") as f:
        return f.read()


class Engine:
    def __init__(self):
        self.thread, self.jpeg, self.frame_id = None, None, 0
        self.stable_frames, self.hold = 5, 1.5
        self.state = dict(running=False, locked=True, gesture="NO HAND", volume=0, progress=0,
                          fingers=[0] * 5, points=[], log=[], count=0, fps=0, error="")

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self.state.update(running=True, error="", locked=True)
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def stop(self):
        self.state["running"] = False
        if self.thread:
            self.thread.join(timeout=3)

    def run(self):
        comtypes.CoInitialize()  # pycaw needs this inside a thread
        s, cap = self.state, None
        try:
            volume = load_volume()
            options = vision.HandLandmarkerOptions(
                base_options=mp_python.BaseOptions(model_asset_buffer=model_bytes()),
                running_mode=vision.RunningMode.VIDEO, num_hands=1,
                min_hand_detection_confidence=0.6, min_tracking_confidence=0.6)
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not cap.isOpened():
                raise RuntimeError("Camera did not open. Close other apps using it, then start again.")
            with vision.HandLandmarker.create_from_options(options) as detector:
                self.loop(cap, detector, volume)
        except Exception as e:
            s["error"] = str(e)
        finally:
            if cap:
                cap.release()
            s.update(running=False, gesture="NO HAND", points=[], fingers=[0] * 5, progress=0, fps=0)
            comtypes.CoUninitialize()

    def loop(self, cap, detector, volume):
        s = self.state
        history, last_fire, latched = [], {}, None
        one_start, toggled, last_ts = None, False, 0
        smooth, prev = volume.GetMasterVolumeLevelScalar(), time.time()
        while s["running"]:
            ok, frame = cap.read()
            if not ok:
                raise RuntimeError("Lost the camera feed. Check the camera, then start again.")
            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            last_ts = max(int(time.monotonic() * 1000), last_ts + 1)
            result = detector.detect_for_video(
                mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), last_ts)
            gesture, hand, points, fingers = "NO HAND", None, [], [0] * 5
            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                gesture = recognize_gesture_v2(hand)
                fingers = [int(detect_thumb(hand))] + count_fingers(hand)
                points = [[round(p.x, 3), round(p.y, 3)] for p in hand]
                h, w = frame.shape[:2]
                px = [(int(p.x * w), int(p.y * h)) for p in hand]
                glow = frame.copy()
                for a, b in LINKS:
                    cv2.line(glow, px[a], px[b], (255, 230, 60), 9, cv2.LINE_AA)
                frame = cv2.addWeighted(glow, 0.35, frame, 0.65, 0)
                for a, b in LINKS:
                    cv2.line(frame, px[a], px[b], (255, 245, 180), 2, cv2.LINE_AA)
                for pt in px:
                    cv2.circle(frame, pt, 5, (216, 79, 255), -1, cv2.LINE_AA)

            now = time.time()
            progress = 0
            if gesture == "ONE FINGER":
                one_start = one_start or now
                progress = 0 if toggled else min((now - one_start) / self.hold, 1)
                if progress >= 1:
                    s["locked"], toggled = not s["locked"], True
            else:
                one_start, toggled = None, False

            history = (history + [gesture])[-self.stable_frames:]
            stable = len(history) == self.stable_frames and len(set(history)) == 1
            if stable and gesture != latched:
                latched = None
            if not s["locked"] and stable and gesture in ACTIONS:
                _, label, cooldown, once = ACTIONS[gesture]
                if not (once and latched == gesture) and now - last_fire.get(gesture, 0) > cooldown:
                    send(gesture)
                    latched = gesture if once else latched
                    last_fire[gesture] = now
                    s["count"] += 1
                    s["log"] = ([dict(id=s["count"], label=label, gesture=gesture,
                                      time=time.strftime("%H:%M:%S"))] + s["log"])[:6]

            if not s["locked"] and gesture == "VOLUME MODE":
                ratio = calculate_distance(hand[4], hand[8]) / calculate_distance(hand[5], hand[17])
                smooth = 0.7 * smooth + 0.3 * min(max((ratio - 0.3) / 1.2, 0), 1)
                volume.SetMasterVolumeLevelScalar(smooth, None)
            else:
                smooth = volume.GetMasterVolumeLevelScalar()

            s.update(gesture=gesture, points=points, fingers=fingers, progress=progress,
                     volume=round(smooth * 100), fps=round(1 / max(now - prev, 0.001)))
            prev = now
            self.jpeg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tobytes()
            self.frame_id += 1


engine = Engine()
app = Flask(__name__)


@app.get("/")
def index():
    return PAGE


@app.get("/state")
def state():
    return jsonify(engine.state)


@app.get("/video")
def video():
    def stream():
        seen = engine.frame_id
        while engine.state["running"]:
            if engine.frame_id != seen:
                seen = engine.frame_id
                yield b"--f\r\nContent-Type: image/jpeg\r\n\r\n" + engine.jpeg + b"\r\n"
            time.sleep(0.01)
    return Response(stream(), mimetype="multipart/x-mixed-replace; boundary=f")


@app.post("/cmd")
def cmd():
    d = request.get_json()
    if d["name"] == "power":
        engine.stop() if engine.state["running"] else engine.start()
    elif d["name"] == "lock":
        engine.state["locked"] = not engine.state["locked"]
    elif d["name"] == "stable":
        engine.stable_frames = int(d["value"])
    elif d["name"] == "hold":
        engine.hold = float(d["value"])
    return jsonify(ok=True)


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Gesture Media Controller</title>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Manrope:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{--bg:#090d26;--panel:#121841;--line:#2a3270;--ink:#eaf0ff;--dim:#8d97c9;--cyan:#3df5ff;--pink:#ff4fd8;--amber:#ffb547;--mood:var(--amber)}
body.live{--mood:var(--cyan)}
*{box-sizing:border-box;margin:0}
body{font:14px Manrope,Segoe UI,sans-serif;color:var(--ink);padding:20px;min-height:100vh;
background:radial-gradient(900px 500px at 15% -10%,#24206b,transparent),radial-gradient(700px 500px at 100% 100%,#3a1456,transparent),var(--bg)}
header{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:16px}
h1{font:700 20px Unbounded,Segoe UI,sans-serif;margin-right:auto}
h2{font:500 13px Unbounded,Segoe UI,sans-serif;margin-bottom:10px}
button{font:800 14px Manrope,Segoe UI,sans-serif;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:99px;padding:11px 22px;cursor:pointer}
button:hover{border-color:var(--cyan)}button:focus-visible,input:focus-visible{outline:2px solid var(--pink)}
#power{background:linear-gradient(90deg,var(--cyan),var(--pink));color:var(--bg);border:0}
main{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:16px}
.stage{position:relative;aspect-ratio:4/3;max-height:68vh;width:100%;background:#050718;border-radius:22px;overflow:hidden;border:2px solid var(--mood);box-shadow:0 0 45px -12px var(--mood);transition:.4s}
.stage img{width:100%;height:100%;object-fit:contain;display:none}
.empty{position:absolute;inset:0;display:grid;place-content:center;text-align:center;padding:20px;color:var(--dim)}
.empty b{font:700 24px Unbounded,sans-serif;color:var(--ink);display:block;margin-bottom:8px}
.tag{position:absolute;left:16px;top:16px;background:#090d26cc;border-radius:99px;padding:7px 16px;font-weight:800;color:var(--mood)}
#name{position:absolute;left:20px;bottom:16px;font:700 clamp(20px,3.4vw,42px) Unbounded,sans-serif;text-shadow:0 0 22px var(--mood),0 2px 4px #000}
#ring{position:absolute;right:18px;bottom:18px;width:84px;height:84px;border-radius:50%;display:none;place-items:center;font-size:30px;
background:radial-gradient(closest-side,var(--bg) 78%,transparent 80%),conic-gradient(var(--pink) calc(var(--p)*1%),var(--line) 0)}
#toast{position:absolute;top:45%;left:50%;translate:-50% -50%;font:700 30px Unbounded,sans-serif;background:#090d26e6;border:2px solid var(--pink);border-radius:18px;padding:18px 30px;white-space:nowrap;opacity:0;pointer-events:none}
#toast.go{animation:pop 1.3s}@keyframes pop{0%{opacity:0;scale:.7}15%,70%{opacity:1;scale:1}100%{opacity:0}}
aside{display:flex;flex-direction:column;gap:14px}
.box{background:#121841b3;border:1px solid var(--line);border-radius:18px;padding:14px}
canvas{width:100%;height:220px}
.dots{display:flex;justify-content:space-between;color:var(--dim);font-size:12px}
.dots span::before{content:"";display:block;width:14px;height:14px;border-radius:50%;margin:0 auto 4px;background:var(--line)}
.dots .on{color:var(--ink)}.dots .on::before{background:var(--cyan);box-shadow:0 0 12px var(--cyan)}
.bar{height:12px;border-radius:9px;background:var(--line);overflow:hidden}.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--cyan),var(--pink));transition:.12s}
li{list-style:none;display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid var(--line)}ul{padding:0}li small{color:var(--dim)}
#guide{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:16px 0}
.g{background:#121841b3;border:1px solid var(--line);border-radius:16px;padding:12px;text-align:center;transition:.2s}
.g i{font-size:30px;font-style:normal;display:block}.g small{color:var(--dim);display:block}
.g.on{border-color:var(--cyan);background:#1c2a66;box-shadow:0 0 24px -6px var(--cyan);translate:0 -4px}
.sliders{display:flex;gap:30px;flex-wrap:wrap;color:var(--dim)}input{vertical-align:middle;accent-color:var(--pink)}
@media(max-width:850px){main{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01s!important;transition:none!important}#toast.go{animation:pop 1.3s!important}}
</style></head><body>
<header><h1>Gesture Media Controller</h1><button id="lock">Unlock controls</button><button id="power">Start camera</button></header>
<main>
<div class="stage"><img id="cam" alt="Live camera"><div class="empty" id="empty"><div><b>Your hand is the remote</b><span id="msg">Press Start camera to begin.</span></div></div>
<div class="tag" id="tag">Locked</div><div id="name"></div><div id="ring">☝️</div><div id="toast"></div></div>
<aside>
<div class="box"><h2>Live hand skeleton</h2><canvas id="hand" width="620" height="440"></canvas><div class="dots" id="dots"><span>Thumb</span><span>Index</span><span>Middle</span><span>Ring</span><span>Pinky</span></div></div>
<div class="box"><h2>Volume <span id="vol">0</span>%</h2><div class="bar"><i id="fill"></i></div></div>
<div class="box"><h2>Recent actions</h2><ul id="log"><li><small>Nothing yet. Unlock, then make a gesture.</small></li></ul></div>
</aside></main>
<div id="guide"></div>
<div class="box sliders"><label>Smoothness <input type="range" id="stable" min="3" max="15" value="5"> <b>5</b> frames</label>
<label>Hold to lock <input type="range" id="hold" min="0.5" max="3" step="0.1" value="1.5"> <b>1.5</b> s</label><span id="fps"></span></div>
<script>
const $=id=>document.getElementById(id);
const G=[["ONE FINGER","☝️","Hold to lock / unlock"],["OPEN PALM","✋","Play / pause"],["THUMBS UP","👍","Volume up"],["THUMBS DOWN","👎","Volume down"],["OK SIGN","👌","Mute / unmute"],["TWO FINGERS","✌️","Next track"],["THREE FINGERS","3️⃣","Previous track"],["VOLUME MODE","🤏","Slide the volume"]];
$("guide").innerHTML=G.map(g=>`<div class="g" data-g="${g[0]}"><i>${g[1]}</i><b>${g[0].toLowerCase()}</b><small>${g[2]}</small></div>`).join("");
const L=[[0,1],[1,2],[2,3],[3,4],[0,5],[5,6],[6,7],[7,8],[5,9],[9,10],[10,11],[11,12],[9,13],[13,14],[14,15],[15,16],[13,17],[17,18],[18,19],[19,20],[0,17]];
const cmd=(name,value)=>fetch("/cmd",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name,value})});
$("power").onclick=()=>cmd("power");$("lock").onclick=()=>cmd("lock");
for(const id of["stable","hold"])$(id).oninput=e=>{e.target.nextElementSibling.textContent=e.target.value;cmd(id,e.target.value)};
const c=$("hand").getContext("2d");
function skeleton(p){
  c.clearRect(0,0,620,440);
  if(!p.length){c.fillStyle="#8d97c9";c.font="26px Manrope,sans-serif";c.textAlign="center";c.fillText("Show your hand to the camera",310,220);return}
  const xs=p.map(q=>q[0]*4),ys=p.map(q=>q[1]*3),x0=Math.min(...xs),y0=Math.min(...ys),w=Math.max(...xs)-x0,h=Math.max(...ys)-y0,k=Math.min(540/w,380/h);
  const P=p.map((q,i)=>[310+(xs[i]-x0-w/2)*k,220+(ys[i]-y0-h/2)*k]);
  c.lineWidth=7;c.lineCap="round";c.strokeStyle="#3df5ff";c.shadowColor="#3df5ff";c.shadowBlur=22;
  for(const[a,b]of L){c.beginPath();c.moveTo(...P[a]);c.lineTo(...P[b]);c.stroke()}
  c.fillStyle="#ff4fd8";c.shadowColor="#ff4fd8";
  for(const q of P){c.beginPath();c.arc(q[0],q[1],9,0,7);c.fill()}
}
let on=false,last=null;
async function tick(){
  try{
    const s=await(await fetch("/state")).json();
    if(s.running!==on){on=s.running;$("cam").style.display=on?"block":"none";$("empty").style.display=on?"none":"grid";
      if(on)$("cam").src="/video?"+Date.now();else $("cam").removeAttribute("src");$("power").textContent=on?"Stop camera":"Start camera"}
    document.body.classList.toggle("live",!s.locked);
    $("tag").textContent=s.locked?"🔒 Locked":"⚡ Active";$("lock").textContent=s.locked?"Unlock controls":"Lock controls";
    $("msg").textContent=s.error||"Press Start camera to begin.";
    $("name").textContent=s.running?s.gesture:"";
    $("ring").style.display=s.progress?"grid":"none";$("ring").style.setProperty("--p",s.progress*100);
    $("vol").textContent=s.volume;$("fill").style.width=s.volume+"%";$("fps").textContent=s.running?s.fps+" FPS":"";
    [...$("dots").children].forEach((d,i)=>d.classList.toggle("on",!!s.fingers[i]));
    document.querySelectorAll(".g").forEach(d=>d.classList.toggle("on",d.dataset.g===s.gesture));
    skeleton(s.points);
    if(last!==null&&s.count>last){const t=$("toast");t.textContent=s.log[0].label;t.classList.remove("go");void t.offsetWidth;t.classList.add("go")}
    last=s.count;
    if(s.log.length)$("log").innerHTML=s.log.map(a=>`<li><b>${a.label}</b><small>${a.time}</small></li>`).join("");
  }catch(e){$("name").textContent="";$("tag").textContent="Disconnected: run python gui.py"}
  setTimeout(tick,80);
}
tick();
</script></body></html>"""

if __name__ == "__main__":
    threading.Timer(1, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(host="127.0.0.1", port=5000, threaded=True)