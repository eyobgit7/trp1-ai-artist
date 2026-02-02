from src.ai_content.providers.google.lyria import Lyria
import asyncio

async def main():
    provider = Lyria()
    await provider.generate(
        prompt="Nostalgic Ethiopian jazz fusion with traditional instruments",
        style="ethiopian-jazz",
        duration=30,
        bpm=85,
        stream=False,  # Important: disable streaming
        output_path="ethio_jazz.wav"
    )

asyncio.run(main())
