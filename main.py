from googleapiclient.discovery import build
from ascii_magic import AsciiArt
import io
import sys

API_KEY = input("Enter your API KEY: ")

CHANNEL_HANDLE = input("Whats the channel handel?: ")

# ---------- YouTube ----------
youtube = build("youtube", "v3", developerKey=API_KEY)

req = youtube.channels().list(
    part="snippet,statistics",
    forHandle=CHANNEL_HANDLE
)

res = req.execute()

if "items" not in res:
    print("Channel not found")
    exit()

ch = res["items"][0]
stats = ch["statistics"]
snippet = ch["snippet"]

logo_url = snippet["thumbnails"]["high"]["url"]

name = snippet["title"]
subs = int(stats.get("subscriberCount", 0))
views = int(stats.get("viewCount", 0))
videos = int(stats.get("videoCount", 0))

monetized = "Probably yes" if subs >= 500 else "Probably no"

low = views / 1000 * 1
high = views / 1000 * 3

art = AsciiArt.from_url(logo_url)

buffer = io.StringIO()
old_stdout = sys.stdout
sys.stdout = buffer

art.to_terminal(columns=30)

sys.stdout = old_stdout

logo_ascii = buffer.getvalue()
logo_lines = logo_ascii.splitlines()

# ---------- INFO ----------
info_lines = [
    f"Channel Name : {name}",
    f"Handle       : {CHANNEL_HANDLE}",
    f"Videos       : {videos}",
    f"Subscribers  : {subs}",
    f"Total Views  : {views}",
    f"Monetized?   : {monetized}",
]

if monetized == "Probably yes":
    info_lines.append(f"Est Earnings : ${low:.2f} - ${high:.2f}")
else:
    info_lines.append("Est Earnings : Not monetized yet")

# pad
max_lines = max(len(logo_lines), len(info_lines))
logo_lines += [""] * (max_lines - len(logo_lines))
info_lines += [""] * (max_lines - len(info_lines))

for l, i in zip(logo_lines, info_lines):
    print(f"{l:<40}  {i}")

