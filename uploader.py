#!/usr/bin/env python3
"""
Horny X Sri Lankan 18+ Porn Syndicate
Telethon Video Uploader with Watermark
======================================
This is a USERBOT (runs on your personal Telegram account).
It can handle LARGE videos (up to ~2GB) because it uses MTProto.

Features:
- Send any direct video URL to your Saved Messages (or any chat)
- Bot downloads it
- Adds elegant "HORNY X" watermark
- Uploads to your content channel (supports very large files)
- Branded captions
- Progress updates

Requirements:
- ffmpeg must be installed on the server
- Good disk space & internet (for large videos)

Watermark style: Smaller "HORNY X" at bottom-left corner (less intrusive)
yt-dlp support: You can now send normal webpage links (not only direct .mp4)

Author: Grok for Aries
"""

import os
import re
import asyncio
import subprocess
import shutil
import tempfile
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.tl.types import DocumentAttributeVideo
import aiohttp

load_dotenv()

# ==================== CONFIG ====================
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
PHONE = os.getenv("PHONE", "")  # or leave empty and login interactively
CHANNEL = os.getenv("CHANNEL", "")  # @channelusername or -100xxxxxxxxx

WATERMARK_TEXT = os.getenv("WATERMARK_TEXT", "HORNY X")
WATERMARK_COLOR = os.getenv("WATERMARK_COLOR", "white")  # or #00BFFF for baby blue

if not API_ID or not API_HASH:
    raise ValueError("API_ID and API_HASH are required in .env (get from my.telegram.org)")

# Session file name (safe to keep)
SESSION_NAME = "hornyx_telethon_session"

# Regex for URLs
URL_REGEX = re.compile(r"https?://\S+")

# Video file extensions for quick check
VIDEO_EXTENSIONS = (".mp4", ".mkv", ".webm", ".mov", ".avi", ".m4v")

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)


def add_watermark_ffmpeg(input_path: Path, output_path: Path) -> None:
    """
    Add elegant 'HORNY X' watermark using ffmpeg.
    NEW STYLE: Smaller text, bottom-left corner (less intrusive on adult content).
    """
    # Updated watermark: smaller + bottom left
    watermark_filter = (
        f"drawtext=text='{WATERMARK_TEXT}':"
        f"fontcolor={WATERMARK_COLOR}:"
        f"fontsize=22:"                    # smaller, elegant
        f"x=20:"                           # left margin
        f"y=h-text_h-20:"                  # bottom-left with margin
        f"box=1:"
        f"boxcolor=black@0.6:"
        f"boxborderw=6:"
        f"shadowcolor=black:"
        f"shadowx=1:"
        f"shadowy=1"
    )

    cmd = [
        "ffmpeg",
        "-y",
        "-i", str(input_path),
        "-vf", watermark_filter,
        "-c:v", "libx264",
        "-preset", "fast",      # fast = quicker, medium = better quality
        "-crf", "20",           # 18-23 is good balance (lower = better quality, bigger file)
        "-c:a", "copy",         # copy audio without re-encoding (faster + no quality loss)
        "-movflags", "+faststart",  # web optimization
        str(output_path)
    ]

    print(f"[FFMPEG] Running watermark command...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print("FFMPEG ERROR:", result.stderr)
        raise RuntimeError(f"Watermarking failed: {result.stderr[:500]}")
    
    print(f"[FFMPEG] Watermark added successfully → {output_path.name}")


async def get_direct_video_url(original_url: str) -> str:
    """
    If the URL is already a direct video file (.mp4 etc), return it.
    Otherwise, use yt-dlp to extract the best direct video URL from the webpage.
    This allows you to send normal webpage links (YouTube, adult sites, your custom host, etc.)
    """
    url_lower = original_url.lower().split("?")[0]
    
    # Quick check: already direct video?
    if any(url_lower.endswith(ext) for ext in VIDEO_EXTENSIONS):
        print("[URL] Direct video link detected.")
        return original_url
    
    # Otherwise, try yt-dlp
    print(f"[YT-DLP] Webpage detected. Extracting best video URL from: {original_url}")
    
    try:
        cmd = [
            "yt-dlp",
            "-f", "bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "--get-url",
            "--no-warnings",
            "--no-playlist",
            original_url
        ]
        
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            timeout=120
        )
        
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip() or "yt-dlp failed to extract video")
        
        # yt-dlp may return multiple lines, take first valid URL
        lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip().startswith("http")]
        if not lines:
            raise RuntimeError("yt-dlp did not return any video URL")
        
        direct_url = lines[0]
        print(f"[YT-DLP] Extracted direct URL: {direct_url[:80]}...")
        return direct_url
        
    except subprocess.TimeoutExpired:
        raise RuntimeError("yt-dlp timed out (page too slow or protected)")
    except FileNotFoundError:
        raise RuntimeError("yt-dlp not installed. Run: pip install yt-dlp")


async def download_video(url: str, dest_path: Path) -> None:
    """Download large video with chunked streaming (memory friendly)."""
    print(f"[DOWNLOAD] Starting download from: {url}")
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Failed to download. HTTP {resp.status}")
            
            total_size = int(resp.headers.get("content-length", 0))
            downloaded = 0
            
            with open(dest_path, "wb") as f:
                async for chunk in resp.content.iter_chunked(1024 * 1024):  # 1MB chunks
                    f.write(chunk)
                    downloaded += len(chunk)
                    
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        if int(percent) % 10 == 0:  # print every 10%
                            print(f"[DOWNLOAD] {percent:.1f}% ({downloaded / 1024 / 1024:.1f} MB)")
    
    print(f"[DOWNLOAD] Completed: {dest_path.name} ({dest_path.stat().st_size / 1024 / 1024:.1f} MB)")


def get_clean_caption(original_text: str, url: str) -> str:
    """Create beautiful branded caption."""
    text = original_text.replace(url, "").strip()
    
    if not text:
        text = "Exclusive premium content"
    
    return (
        f"🔥 <b>HORNY X • SRI LANKAN 18+</b>\n"
        f"<i>The Syndicate • Premium Experience</i>\n\n"
        f"{text}\n\n"
        f"💎 Exclusive • Cinematic • Unforgettable"
    )


@client.on(events.NewMessage(from_users="me"))
async def handle_upload_request(event):
    """Main handler - triggered when YOU send a message containing a URL."""
    message = event.message
    text = message.text or ""
    
    urls = URL_REGEX.findall(text)
    if not urls:
        return  # ignore messages without URL
    
    url = urls[0]
    
    status_msg = await event.reply("⏳ <b>Horny X Uploader</b>\n\nProcessing link... Please wait.")
    
    temp_dir = Path(tempfile.mkdtemp(prefix="hornyx_"))
    input_path = temp_dir / "original_video.mp4"
    output_path = temp_dir / "watermarked_hornyx.mp4"
    
    try:
        # 1. Convert webpage link → direct video URL (using yt-dlp if needed)
        await status_msg.edit("🔍 <b>Extracting video link...</b>\n(Direct link or yt-dlp)")
        direct_url = await get_direct_video_url(url)
        
        # 2. Download the (possibly extracted) direct video
        await status_msg.edit("📥 <b>Downloading video...</b>\nThis may take a while for large files.")
        await download_video(direct_url, input_path)
        
        # 2. Watermark
        await status_msg.edit("🎨 <b>Adding HORNY X watermark...</b>\nBrand protection + luxury touch.")
        add_watermark_ffmpeg(input_path, output_path)
        
        # 3. Upload to channel
        await status_msg.edit("📤 <b>Uploading to your channel...</b>\nLarge files can take several minutes.")
        
        caption = get_clean_caption(text, url)
        
        # Upload with progress (simple version)
        await client.send_file(
            CHANNEL,
            file=output_path,
            caption=caption,
            supports_streaming=True,
            force_document=False,
            attributes=[DocumentAttributeVideo(
                duration=0,  # let Telegram detect
                w=0,
                h=0,
                round_message=False
            )]
        )
        
        await status_msg.edit(
            "✅ <b>Successfully uploaded!</b>\n\n"
            f"Watermarked with <b>{WATERMARK_TEXT}</b>\n"
            "Posted to your content channel."
        )
        
        print(f"[SUCCESS] Video uploaded to {CHANNEL}")
        
    except Exception as e:
        error_text = str(e)[:300]
        print(f"[ERROR] {error_text}")
        await status_msg.edit(f"❌ <b>Error occurred:</b>\n<code>{error_text}</code>\n\nCheck terminal logs for details.")
    
    finally:
        # Always cleanup temp files
        try:
            shutil.rmtree(temp_dir)
            print("[CLEANUP] Temporary files removed.")
        except Exception as cleanup_err:
            print(f"[CLEANUP WARNING] {cleanup_err}")


async def main():
    print("🚀 Starting Horny X Telethon Uploader (with watermark)...")
    print(f"Target channel: {CHANNEL}")
    print(f"Watermark text: {WATERMARK_TEXT}")
    
    await client.start(phone=PHONE if PHONE else None)
    print("✅ Logged in successfully!")
    print("Send any video URL to your Saved Messages (or any chat) and I will process it.")
    
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
