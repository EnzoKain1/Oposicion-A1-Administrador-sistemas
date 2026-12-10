import json, wave, os, subprocess, sys
exec(open('/home/claude/video/render.py').read().split("if __name__")[0])
import hashlib
PART = int(sys.argv[1]); S = PARTS[PART]
PX = '' if TOPIC == 'IV.1' else TOPIC.replace('.', '') + '_'
H8 = lambda t: hashlib.md5(t.encode()).hexdigest()[:12]
SR = 22050; FPS = 30
GAP = 0.35; SCENE_GAP = 0.9; LEAD = 0.6
os.makedirs(f'{PX}scenes{PART}', exist_ok=True); os.makedirs(f'{PX}st{PART}', exist_ok=True)
pcm = bytearray(); t = 0
def sil(sec):
    global t
    n = int(round(sec * SR)); pcm.extend(b'\x00\x00' * n); t += n
plan = []  # (scene, state, start_sample, end_sample)
sil(LEAD)
for i, s in enumerate(S):
    nseg = 1 + len(s['items'])
    for j in range(nseg):
        st = t
        with wave.open(f'aud2/{H8(([s["intro"]]+[n for _,n in s["items"]])[j])}.wav') as w:
            assert w.getframerate() == SR
            fr = w.readframes(w.getnframes()); pcm.extend(fr); t += len(fr) // 2
        sil(GAP + (SCENE_GAP if j == nseg - 1 else 0))
        plan.append((i, j, st, t))
# la primera escena empieza en 0 (incluye el lead)
plan[0] = (plan[0][0], plan[0][1], 0, plan[0][3])
with wave.open(f'{PX}narracion{PART}.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(pcm))
fr = lambda smp: round(smp / SR * FPS)
only = set(int(a) for a in sys.argv[2:])
for i, s in enumerate(S):
    if only and i not in only: continue
    states = [p for p in plan if p[0] == i]
    lines = []; total = 0
    for (_, j, a, b) in states:
        n = fr(b) - fr(a); total += n
        p = f'{PX}st{PART}/{i:02d}_{j}.png'; frame(i, j).save(p)
        lines.append(f"file '{os.path.abspath(p)}'\nduration {n / FPS:.6f}")
    lines.append(f"file '{os.path.abspath(p)}'")
    open(f'{PX}st{PART}/{i:02d}.txt', 'w').write('\n'.join(lines) + '\n')
    tmp = f'{PX}scenes{PART}/{i:02d}.tmp.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{PX}st{PART}/{i:02d}.txt',
                        '-vf', f'fps={FPS},format=yuv420p', '-frames:v', str(total), '-c:v', 'libx264', '-preset', 'veryfast',
                        '-tune', 'stillimage', '-crf', '20', '-r', str(FPS), tmp])
    if r.returncode == 0: os.replace(tmp, f'{PX}scenes{PART}/{i:02d}.mp4')
    else: print('fallo', i); sys.exit(1)
    print(i, total, flush=True)
