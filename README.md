# Horny X Telethon Video Uploader (with Watermark)

**For Horny X Sri Lankan 18+ Porn Syndicate**  
Luxury Adult Content Distribution Tool

This is a **Userbot** (runs on your own Telegram account) that can handle **very large videos** (hundreds of MB to 2GB+). It automatically adds an elegant "HORNY X" watermark before posting to your channel.

---

## ✨ What it does

1. You send **any video link** (direct .mp4 **or** normal webpage link) to your Saved Messages
2. Bot uses **yt-dlp** to extract direct video if needed
3. Downloads the video (memory-friendly)
4. Adds elegant small **"HORNY X"** watermark at **bottom-left** corner
5. Uploads watermarked video to your content channel (large files supported)
6. Sends you nice status updates

Perfect for protecting your premium content and building brand recognition.

---

## ⚠️ Requirements (Server Side)

### 1. ffmpeg (MANDATORY for watermark)
```bash
# Ubuntu / Debian
sudo apt update
sudo apt install ffmpeg -y

# Check installation
ffmpeg -version
```

### 2. yt-dlp (for webpage link support)
```bash
pip install yt-dlp
```
(or it will be installed automatically via requirements.txt)

### 3. Python 3.10+
### 4. Decent VPS with storage & bandwidth
- Large videos need disk space (at least 2x video size temporarily)
- Good upload speed recommended

---

## 🚀 Setup Instructions

### Step 1: Get API credentials
1. Go to https://my.telegram.org
2. Login with your phone number
3. Go to **API development tools**
4. Create new app (any name)
5. Copy **API ID** and **API HASH**

### Step 2: Prepare environment
```bash
cd hornyx_telethon_uploader
cp .env.example .env
nano .env   # or use any editor
```

Fill in:
- `API_ID` and `API_HASH`
- `PHONE` (your number with country code, e.g. +9477xxxxxxx)
- `CHANNEL` (your content channel @username or -100ID)
- `WATERMARK_TEXT=HORNY X` (already set)

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: First run (login)
```bash
python uploader.py
```

- It will ask for your phone code (sent by Telegram)
- Enter the code
- It will create `hornyx_telethon_session.session` file (keep it safe!)

After first login, it runs automatically.

---

## 📱 Daily Usage

### Method 1: Saved Messages (Recommended)
1. Open **Saved Messages** in Telegram (your own chat)
2. Send the direct video link:
   ```
   https://yourwebsite.com/videos/premium-scene-12.mp4
   
   New villa shoot – full uncut action 🔥
   ```
3. The userbot will:
   - Reply with progress
   - Download + watermark + upload to channel
   - Confirm when done

### Method 2: Any private chat
Just send the URL in any chat where the userbot account can see it. It only reacts to messages **from you**.

---

## 🎨 Watermark Details (Updated)

Current style:
- Text: **HORNY X** (smaller & elegant)
- Position: **Bottom-left** corner (less intrusive on adult content)
- Elegant black semi-transparent box + subtle shadow
- Color: White (change to baby blue `#00BFFF` in `.env` if preferred)

You can easily customize by editing the `add_watermark_ffmpeg` function in `uploader.py`.

Want logo image + text, different size/position? Just tell me.

---

## 🛠️ Customization Options (I can add)

- Multiple watermarks (logo + text)
- Different position per video orientation (vertical/horizontal)
- Auto thumbnail generation
- Queue system (process multiple URLs)
- Integration with your NexusAccess payment system
- Different channels for teaser vs full content
- Delete original message after processing
- Better progress bar with percentage

---

## 🔒 Security & Privacy

- Runs on **your own account** (userbot)
- Only reacts to messages **sent by you**
- Session file is local
- No one else can control it
- Perfect for private syndicate operations

---

## ❓ Common Issues

**"ffmpeg not found"**  
→ Install ffmpeg (see top of this file)

**"Chat not found" or permission error**  
→ Make sure the account running the bot is **admin** in the target channel with post permission.

**Very slow upload**  
→ Use a VPS close to Telegram servers (Singapore, Netherlands, etc.)

**Out of disk space**  
→ Large videos need space. Clean `/tmp` regularly or increase VPS storage.

---

## 📞 Need changes?

Just tell me:
- "make watermark bigger / different color / add logo"
- "support webpage links (not only direct mp4)"
- "add progress percentage during upload"
- "make it work with multiple channels"

I will update the code for you.

---

**Built exclusively for Horny X Sri Lankan 18+ Porn Syndicate**  
Cinematic • Exclusive • Premium

Stay luxurious 🔥
