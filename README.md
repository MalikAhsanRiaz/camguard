# 🛡️ CamGuard Lab

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Tests](https://img.shields.io/badge/Tests-4%20passing-brightgreen) ![Live Demo](https://img.shields.io/badge/Live%20Demo-Try%20Now-red)

🎮 **Live demo (no download):** https://malik-ahsan-riaz.github.io/camguard/


**Detect camera-permission phishing pages, block them, and teach people to
spot them — without harming anyone.**

Camphishing pages use lures (free followers, gifts, live video) to trick
people into tapping the browser's "Allow camera" button. CamGuard studies
this attack from the **defensive** side:

1. **Detector** (`camguard.py`) — scores a URL + page text for red flags:
   shortened links, plain HTTP, IP-address domains, brand impersonation,
   and "click Allow" lure language. Verdict: `ALLOW / REVIEW / BLOCK`
   with a 0–100 risk score.
2. **Awareness demo** (`demo/index.html`) — shows a mock phishing page,
   highlights every red flag, and ends with a 3-question quiz. The demo
   **never turns on a camera** and sends nothing anywhere.

## Results

| Link | Score | Verdict |
|---|---|---|
| `https://youtube.com/watch?v=abc` | 0/100 | ✅ ALLOW |
| `http://bit.ly/free` ("Win iPhone! Click Allow…") | 100/100 | 🔴 BLOCK |
| `https://youtube-free-gift.example.xyz` | 95/100 | 🔴 BLOCK |

## Check any link yourself

```bash
python camguard.py "http://bit.ly/free" "Win iPhone click allow camera"
```

## Installation

**Requirements:** Python 3.9+ only. No dependencies.

### Windows
1. Install Python from [python.org](https://www.python.org/downloads/) and tick **"Add Python to PATH"**.
2. On this repo page, click the green **Code** button → **Download ZIP**, then extract it.
   (Or with Git installed: `git clone https://github.com/Malik-Ahsan-Riaz/camguard.git`)
3. Open the extracted folder, click the address bar, type `cmd`, press Enter.
4. Run:
   ```powershell
   python camguard.py
   ```
   Or double-click `demo/index.html` for the awareness demo.

### Kali / Linux
```bash
git clone https://github.com/Malik-Ahsan-Riaz/camguard.git
cd camguard
python3 camguard.py
python3 -m unittest discover tests
```

## The real lesson

The real protection is a habit, not a tool: on an unknown link, **never tap
Allow** for camera/mic/location. Read the domain first, and be suspicious of
anything promising free gifts.

## Ethics

Lab/awareness project only. Never use phishing techniques against real people.

## License

MIT — built by [Malik Ahsan Riaz](https://github.com/Malik-Ahsan-Riaz) ·
[Portfolio](https://malik-ahsan-riaz.github.io)
