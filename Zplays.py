import os
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Z PLAYS WEBSITE
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

html = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Z PLAYS | Official Website</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #050208;
    color: white;
    min-height: 100vh;
    overflow-x: hidden;
}

/* Background */
.background {
    position: fixed;
    inset: 0;
    background:
      linear-gradient(180deg,
      rgba(0,0,0,0.45),
      rgba(0,0,0,0.82)),
      url("palm.jpg") center center / cover no-repeat;
    z-index: -2;
}

.background::after {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(
      circle at center,
      rgba(130,40,255,0.13),
      transparent 70%);
}

/* Header */
header {
    padding: 25px 8%;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-size: 27px;
    font-weight: 900;
    letter-spacing: 3px;
    color: #c18aff;
    text-shadow: 0 0 15px #a000ff;
}

header span {
    font-size: 13px;
    color: #c9b4e8;
}

/* Main */
main {
    min-height: 75vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 30px 20px;
}

.container {
    width: 100%;
    max-width: 600px;
    text-align: center;
    padding: 45px 25px;
    border: 1px solid rgba(190,120,255,0.3);
    border-radius: 25px;
    background: rgba(15, 5, 25, 0.72);
    backdrop-filter: blur(12px);
    box-shadow: 0 0 40px rgba(140,0,255,0.15);
    animation: appear 1.2s ease;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.main-logo {
    font-size: clamp(48px, 12vw, 75px);
    font-weight: 1000;
    color: white;
    letter-spacing: 5px;
    text-shadow:
      0 0 10px #a855ff,
      0 0 30px #9200ff,
      0 0 60px #7800ff;
}

.subtitle {
    color: #c7a8e9;
    margin-top: 12px;
    font-size: 15px;
    letter-spacing: 2px;
}

.line {
    width: 100px;
    height: 3px;
    background: #b45cff;
    margin: 25px auto;
    box-shadow: 0 0 15px #a000ff;
    border-radius: 10px;
}

/* Social Cards */
.social-title {
    margin: 25px 0;
    font-size: 19px;
    color: #e3caff;
}

.social-card {
    background: rgba(130,60,190,0.12);
    border: 1px solid rgba(190,120,255,0.3);
    border-radius: 15px;
    padding: 20px;
    margin: 15px 0;
    transition: 0.3s;
}

.social-card:hover {
    transform: translateY(-5px);
    border-color: #c27aff;
    box-shadow: 0 0 20px rgba(160,50,255,0.3);
}

.social-card h3 {
    font-size: 19px;
    margin-bottom: 10px;
}

.social-card p {
    color: #c9b5df;
    margin-bottom: 18px;
    direction: ltr;
}

.btn {
    display: inline-block;
    padding: 12px 30px;
    border-radius: 10px;
    text-decoration: none;
    color: white;
    font-weight: bold;
    background: linear-gradient(100deg,#7900d9,#bb50ff);
    border: none;
    cursor: pointer;
    font-size: 14px;
    transition: 0.3s;
    box-shadow: 0 0 15px rgba(160,50,255,0.25);
}

.btn:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px #a000ff;
}

.youtube {
    background: linear-gradient(100deg,#b90020,#ff1744);
    box-shadow: 0 0 15px rgba(255,0,50,0.2);
}

footer {
    text-align: center;
    padding: 20px;
    color: #a58bbd;
    font-size: 12px;
}

footer span {
    color: #c17aff;
}

/* Mobile */
@media(max-width:480px) {
    header {
        padding: 20px;
    }

    .container {
        padding: 35px 18px;
    }
}
</style>
</head>

<body>

<div class="background"></div>

<header>
    <div class="logo">Z PLAYS</div>
    <span>OFFICIAL WEBSITE</span>
</header>

<main>
<div class="container">

    <h1 class="main-logo">Z PLAYS</h1>

    <p class="subtitle">
        WELCOME TO MY OFFICIAL WEBSITE
    </p>

    <div class="line"></div>

    <h2 class="social-title">
        Subscribe
    </h2>

    <!-- Discord -->
    <div class="social-card">
        <h3>
    <img src="https://cdn.simpleicons.org/discord/5865F2"
    width="25" style="vertical-align:middle;">
    DISCORD
</h3>
        <p>zuheirsyr</p>

        <button class="btn" onclick="copyDiscord()">
         copy my name
        </button>
    </div>

    <!-- YouTube -->
    <div class="social-card">
        <h3>
    <img src="https://cdn.simpleicons.org/youtube/FF0033"
    width="28" style="vertical-align:middle;">
    YOUTUBE
</h3>
        <p>@ZPLAYS96</p>

        <a class="btn youtube"
           href="https://youtube.com/@zplays96?si=L3dhCbMRdZcYyt1M"
           target="_blank">
            My Chanel
        </a>
    </div>

</div>
</main>

<footer>
    © 2026 <span>Z PLAYS</span> - ALL RIGHTS RESERVED
</footer>

<script>
function copyDiscord() {
    navigator.clipboard.writeText("zuheirsyr")
    .then(() => {
        alert("تم نسخ اسم Discord بنجاح 💜");
    })
    .catch(() => {
        alert("اسم حسابي على Discord: zuheirsyr");
    });
}
</script>

</body>
</html>
"""

# Create website file
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("================================")
print("       Z PLAYS WEBSITE")
print("================================")

if not os.path.exists("palm.jpg"):
    print("ضع صورة الخلفية باسم palm.jpg بجانب ملف Python")

server = HTTPServer(("0.0.0.0", 8000), SimpleHTTPRequestHandler)

print("Website is running!")
print("Open: http://127.0.0.1:8000")

try:
    webbrowser.open("http://127.0.0.1:8000")
    server.serve_forever()
except KeyboardInterrupt:
    print("Server stopped!")
    server.server_close()
