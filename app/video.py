import subprocess
import os

def reencode(t1, t2):
    cmd = [
        "ffmpeg", "-y",
        "-i", f"uploads/{t1}",
        "-map", "0:v:0",
        "-map", "0:a:0",
        "-c:v", "libvpx-vp9",
        "-crf", "36",
        "-b:v", "0",
        "-cpu-used", "8",
        "-row-mt", "1",
        "-tile-columns", "4",
        "-c:a", "libopus",
        f"uploads/{t2}"
    ]
    subprocess.run(cmd)
    os.remove(f'uploads/{t1}')



def gerar_segmentos(titulo_video, inicio, fim, nome, pasta):
    subprocess.run([
        "ffmpeg", "-y",
        "-ss", inicio,
        "-to", fim,
        "-i", f"uploads/{titulo_video}",
        "-c", "copy",
        f"{pasta}/{nome}.webm"
    ], check=True)

