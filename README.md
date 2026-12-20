# 🛡️ CamGuard Lab

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Tests](https://img.shields.io/badge/Tests-6%20passing-brightgreen) ![Live Demo](https://img.shields.io/badge/Live%20Demo-Try%20Now-red)

🎮 **Live demo (no download):** https://malikahsanriaz.github.io/camguard/


**Detect camera-permission phishing pages, block them, and teach people to
spot them — without harming anyone.**

Camphishing pages use lures (free followers, gifts, live video) to trick
people into tapping the browser's "Allow camera" button. CamGuard studies
this attack from the **defensive** side:

1. **Detector** (`camguard.py`) — scores a URL + page text for red flags:
   shortened links, plain HTTP, IP-address domains, brand impersonation,
   and "click Allow" lure language. Verdict: `ALLOW / REVIEW / BLOCK`
   with a 0–100 risk score.
2. **Awareness demo** (`demo/index.html`) — shows a mock phishing page;
   "Allow" dabao to teen red flags samne aa jatay hain. The demo
   **never turns on a camera** and sends nothing anywhere.

## Screenshots

![CamGuard checking links in terminal](docs/terminal.png)

Asal YouTube link ko 0/100 ALLOW mila, aur fake bit.ly walay lure ko 100/100 BLOCK.

## Results

| Link (+ page text, agar diya ho) | Score | Verdict |
|---|---|---|
| `https://youtube.com/watch?v=abc` | 0/100 | ✅ ALLOW |
| `http://bit.ly/free` + "Win iPhone click allow camera" | 100/100 | 🔴 BLOCK |
| `https://youtube-free-gift.example.xyz` (sirf link, text nahi) | 35/100 | 🟠 REVIEW |
| Wahi link + "free followers - verify age, camera permission" | 95/100 | 🔴 BLOCK |

Sirf link dene se score kam aa sakta hai, kyunke lalach wali language page
ke text mein hoti hai. Page par jo likha nazar aye, wo bhi saath do.

## Check any link yourself

```bash
python3 camguard.py "http://bit.ly/free" "Win iPhone click allow camera"
# Windows par python3 ki jagah python likho
```

## Installation

Sirf Python 3.9 ya us se naya chahiye, koi extra library nahi lagti.
Bina download kiye live demo bhi hai: https://malikahsanriaz.github.io/camguard/

### Windows

1. [python.org](https://www.python.org/downloads/) se Python install karo
   aur setup mein **"Add Python to PATH"** par tick lagao.
2. Is page par green **Code** button, phir **Download ZIP**. ZIP extract kar lo.
3. Extract kiye hue folder mein jao, address bar par click karke `cmd`
   likho aur Enter dabao.
4. Check karo: `python --version`
5. Koi link check karo:

   ```bat
   python camguard.py "https://youtube.com/watch?v=abc"
   ```

   Awareness demo ke liye `demo/index.html` double-click karke khol lo.
   Demo camera kabhi on nahi karta.

### Kali / Linux

```bash
git clone https://github.com/MalikAhsanRiaz/camguard.git
cd camguard
python3 --version
python3 camguard.py "https://youtube.com/watch?v=abc"
python3 -m unittest discover tests
```

### Usage examples

```bash
# saaf link check karo
python3 camguard.py "https://youtube.com/watch?v=abc"

# mashkook link, saath mein page par likha text bhi do
python3 camguard.py "http://bit.ly/free" "Win iPhone click allow camera"

# brand ki nakal wala link
python3 camguard.py "https://youtube-free-gift.example.xyz"
```

Score 0-100 ata hai: kam score matlab ALLOW, zyada matlab BLOCK.
Saath mein wajah bhi likhi ati hai ke link mashkook kyun laga.

## The real lesson

The real protection is a habit, not a tool: on an unknown link, **never tap
Allow** for camera/mic/location. Read the domain first, and be suspicious of
anything promising free gifts.

## Ethics

Lab/awareness project only. Never use phishing techniques against real people.

## License

MIT — built by [Malik Ahsan Riaz](https://github.com/MalikAhsanRiaz) ·
[Portfolio](https://malikahsanriaz.github.io)
