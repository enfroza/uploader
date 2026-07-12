#!/usr/bin/env python3
"""
Horny X Sri Lankan 18+ Porn Syndicate
Telethon Video Uploader - FAST VERSION
======================================
- No Watermark (fast upload)
- Progress bar during upload
- yt-dlp support for webpage links
- Clean error handling
"""

import os
import re
import asyncio
import subprocess
import shutil
import tempfile
from pathlib import Path

from dotenv import load_dotenv
from telethon import TelegramClient, events
import aiohttp

load_dotenv()

# ==================== CONFIG ====================
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
PHONE = os.getenv("PHONE", "")
CHANNEL = os.getenv("CHANNEL", "")

if not API_ID or not API_HASH:
    raise ValueError("API_ID and API_HASH are required in .env")

SESSION_NAME = "hornyx_telethon_session"
URL_REGEX = re.compile(r"https?://\S+")
VIDEO_EXTENSIONS = (".mp4", ".mkv", ".webm", ".mov", ".avi", ".m4v")

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)


async def get_direct_video_url(original_url: str) -> str:
    """Extract direct video URL using yt-dlp if needed"""
    url_lower = original_url.lower().split("?")[0]
    
    if any(url_lower.endswith(ext) for ext in VIDEO_EXTENSIONS):
        return original_url
    
    print(f"[YT-DLP] Webpage detected. Extracting from: {original_url}")
    
    cmd = [
        "yt-dlp",
        "-f", "bestvideo[ext=mp4][height<=1080]+bestaudio/best",
        "--get-url",
        "--no-warnings",
        "--no-playlist",
        original_url
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    
    if result.returncode != 0:
        raise RuntimeError(f"yt-dlp failed: {result.stderr.strip()}")
    
    lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip().startswith("http")]
    if not lines:
        raise RuntimeError("yt-dlp did not return video URL")
    
    return lines[0]


async def download_video(url: str, dest_path: Path) -> None:
    """Download video with chunked streaming"""
    print(f"[DOWNLOAD] Starting: {url}")
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Download failed. HTTP {resp.status}")
            
            total_size = int(resp.headers.get("content-length", 0))
            downloaded = 0
            
            with open(dest_path, "wb") as f:
                async for chunk in resp.content.iter_chunked(1024 * 1024):
                    f.write(chunk)
                    downloaded += len(chunk)
                    
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        if int(percent) % 10 == 0:
                            print(f"[DOWNLOAD] {percent:.1f}%")
    
    print(f"[DOWNLOAD] Completed: {dest_path.name}")


def get_clean_caption(original_text: str, url: str) -> str:
    """Create branded caption"""
    text = original_text.replace(url, "").strip()
    if not text:
        text = "Exclusive premium content"
    
    return (
        f"🔥 <b>HORNY X • SRI LANKAN 18+</b>\n"
        f"<i>The Syndicate • Premium Experience</i>\n\n"
        f"{text}\n\n"
        f"💎 Exclusive • Cinematic"
    )


async def upload_progress(current, total, status_msg):
    """Progress bar updater"""
    if total:
        percent = current * 100 / total
        if percent % 5 == 0 or percent >= 99:
            try:
                await status_msg.edit(f"📤 Uploading to channel... {percent:.1f}%")
            except:
                pass


@client.on(events.NewMessage(from_users="me"))
async def handle_upload_request(event):
    """Main handler - Fast version with progress bar"""
    message = event.message
    text = message.text or ""
    
    urls = URL_REGEX.findall(text)
    if not urls:
        return
    
    url = urls[0]
    status_msg = await event.reply("⏳ <b>Horny X Uploader</b>\n\nProcessing link...")
    
    temp_dir = Path(tempfile.mkdtemp(prefix="hornyx_"))
    input_path = temp_dir / "video.mp4"
    
    try:
        # Resolve channel
        try:
            entity = await client.get_entity(CHANNEL)
            print(f"[CHANNEL] Successfully resolved: {getattr(entity, 'title', CHANNEL)}")
        except Exception as resolve_err:
            await status_msg.edit("❌ Cannot access channel. Make sure you are admin.")
            return
        
        # Extract direct URL
        await status_msg.edit("🔍 Extracting video link...")
        direct_url = await get_direct_video_url(url)
        
        # Download
        await status_msg.edit("📥 Downloading video...")
        await download_video(direct_url, input_path)
        
        # Upload with progress bar
        await status_msg.edit("📤 Uploading to channel... 0%")
        await client.send_file(
            entity,
            file=input_path,
            caption=get_clean_caption(text, url),
            supports_streaming=True,
            progress_callback=lambda current, total: upload_progress(current, total, status_msg)
        )
        
        await status_msg.edit("✅ Video uploaded successfully!")
        
    except Exception as e:
        error_text = str(e)[:300]
        await status_msg.edit(f"❌ Error occurred:\n<code>{error_text}</code>")
        print(f"[ERROR] {e}")
        
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


async def main():
    print("🚀 Starting Horny X Telethon Uploader (Fast Version)...")
    print(f"Target channel: {CHANNEL}")
    
    await client.start(phone=PHONE if PHONE else None)
    print("✅ Logged in successfully!")
    print("Send any video URL to Saved Messages and I will upload it.")
    
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
