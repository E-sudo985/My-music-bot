from pyrogram import Client, filters
import yt_dlp
import os

# መረጃዎችህ
API_ID = 27711583
API_HASH = "79466a40023cc97fc5d5c52ef7bc51e0"
BOT_TOKEN = "7976176485:AAFJFoXNXi7a2edJqhTmo6lnEWVmqJ9KD3M"

app = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text("👋 ሰላም! የዘፈኑን ስም ይላኩ። በ Render ሰርቨር ዳታ በነጻ አወርድልዎታለሁ።")

@app.on_message(filters.text & ~filters.command("start"))
async def download_music(client, message):
    m = await message.reply_text("🔍 በመፈለግ ላይ...")
    ydl_opts = {
        'format': 'bestaudio/best',
        'default_search': 'ytsearch',
        'outtmpl': '%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(message.text, download=True)['entries'][0]
            file_name = ydl.prepare_filename(info).rsplit('.', 1)[0] + ".mp3"
        await message.reply_audio(audio=file_name, title=info['title'])
        os.remove(file_name)
        await m.delete()
    except Exception as e:
        await m.edit(f"❌ ስህተት: {str(e)}")


import asyncio

async def main():
    async with app:
        print("ቦቱ ስራ ጀምሯል!")
        await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
