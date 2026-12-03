"""Free voiceover with Kokoro (open source). Usage: python3 $PIPE/tts.py script.txt vo.mp3
script.txt = spoken text only. Voice: am_michael (Fabio's pick), speed 1.05."""
import os, sys, subprocess, urllib.request
D = os.path.expanduser('~/kokoro'); os.makedirs(D, exist_ok=True)
B = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for f in ['kokoro-v1.0.onnx', 'voices-v1.0.bin']:
    p = os.path.join(D, f)
    if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
        subprocess.run(['curl', '-sL', '-o', p, B + f], check=True)
try:
    import kokoro_onnx, soundfile
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'kokoro-onnx', 'soundfile'], check=True)
import soundfile as sf
from kokoro_onnx import Kokoro
text = open(sys.argv[1]).read().strip()
out = sys.argv[2] if len(sys.argv) > 2 else 'vo.mp3'
k = Kokoro(os.path.join(D, 'kokoro-v1.0.onnx'), os.path.join(D, 'voices-v1.0.bin'))
s, sr = k.create(text, voice=os.environ.get('VOICE', 'am_michael'), speed=float(os.environ.get('SPEED', '1.05')), lang='en-us')
sf.write('vo.wav', s, sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'vo.wav', '-af', 'apad=pad_dur=0.6', '-b:a', '192k', out], check=True)
print('wrote', out, round(len(s) / sr, 1), 's')
