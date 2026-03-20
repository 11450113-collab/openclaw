import os
import discord
from discord.ext import commands
import requests

DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')
API_URL = "https://models.inference.ai.azure.com/chat/completions"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

def get_ai_response(user_input):
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messages": [
            {"role": "system", "content": "你是一個專業的 OpenClaw 助手，請用繁體中文回答。"},
            {"role": "user", "content": user_input}
        ],
        "model": "gpt-4o",
        "temperature": 0.8
    }
    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"❌ AI 請求出錯: {str(e)}"

@bot.event
async def on_ready():
    print(f'✅ 機器人 {bot.user} 已啟動！')
    await bot.change_presence(activity=discord.Game(name="OpenClaw 🏴‍☠️"))

@bot.command()
async def ask(ctx, *, question: str):
    async with ctx.typing():
        answer = get_ai_response(question)
        await ctx.reply(answer)

@bot.command()
async def status(ctx):
    await ctx.send("🏴‍☠️ **OpenClaw 狀態報告：** 服務器運行中，準備好起航了！")

if __name__ == "__main__":
    if not DISCORD_TOKEN or not GITHUB_TOKEN:
        print("⚠️ 錯誤：找不到 DISCORD_TOKEN 或 GITHUB_TOKEN 環境變數！")
    else:
        bot.run(DISCORD_TOKEN)
