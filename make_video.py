import shutil
import subprocess
import sys
from pathlib import Path

folder = Path(__file__).parent
image = folder / "Pencil Sketch Proposal Moment.png"
audio = folder / "our_forever_starts_today.mp3"
output = folder / "output.mp4"

if not shutil.which("ffmpeg"):
    sys.exit("FFmpeg not found. Install it and restart VS Code.")

for f in (image, audio):
    if not f.exists():
        sys.exit(f"File not found: {f}")

# Scale image to fit 1920x1080 without stretching, add black bars only if needed
video_filter = (
    "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
    "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,"
    "format=yuv420p"
)

cmd = [
    "ffmpeg", "-y",
    "-loop", "1", "-framerate", "5", "-i", str(image),
    "-i", str(audio),
    "-vf", video_filter,
    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "stillimage",
    "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
    "-shortest",
    "-movflags", "+faststart",
    str(output),
]

subprocess.run(cmd, check=True)
print(f"Done: {output}")