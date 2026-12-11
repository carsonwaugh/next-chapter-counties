"""Original synthesized arrangement of the public-domain Silent Night melody."""
from pathlib import Path
import numpy as np,wave,json
SR=22050;beat=.36
# Durations are eighth-note units, in 6/8 time. Two verses plus a short introduction.
phrase=[('G4',3),('A4',1),('G4',2),('E4',6),('G4',3),('A4',1),('G4',2),('E4',6),('D5',4),('D5',2),('B4',6),('C5',4),('C5',2),('G4',6),('A4',4),('A4',2),('C5',3),('B4',1),('A4',2),('G4',3),('A4',1),('G4',2),('E4',6),('A4',4),('A4',2),('C5',3),('B4',1),('A4',2),('G4',3),('A4',1),('G4',2),('E4',6),('D5',4),('D5',2),('F5',3),('D5',1),('B4',2),('C5',6),('E5',6),('C5',2),('G4',2),('E4',2),('G4',3),('F4',1),('D4',2),('C4',12)]
units=sum(d for _,d in phrase);intro=12*beat;verse=units*beat;duration=intro+verse*2+6;audio=np.zeros((int(SR*duration),2),dtype=np.float32)
notes={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(note):return 12*(int(note[-1])+1)+notes[note[0]]
def add(note,start,dur,amp=.12,style='bell',pan=.5,transpose=0):
 f=440*2**((midi(note)+transpose-69)/12);n=int(SR*dur);t=np.arange(n,dtype=np.float32)/SR
 if style=='bell':
  env=np.minimum(t/.012,1)*np.exp(-t*1.4);sig=(np.sin(2*np.pi*f*t)+.23*np.sin(2*np.pi*f*2*t)*np.exp(-t)+.10*np.sin(2*np.pi*f*3*t)*np.exp(-t*2))*env
 elif style=='pad':
  env=np.minimum(t/.5,1)*np.minimum(np.maximum(dur-t,0)/.7,1);sig=(np.sin(2*np.pi*f*t)+.12*np.sin(2*np.pi*f*2*t)+.10*np.sin(2*np.pi*f*1.002*t))*env
 else:
  env=np.minimum(t/.015,1)*np.exp(-t*2);sig=(np.sin(2*np.pi*f*t)+.2*np.sin(2*np.pi*f*2*t))*env
 i=int(start*SR);j=min(i+n,len(audio));sig=sig[:j-i]*amp;audio[i:j,0]+=sig*np.sqrt(1-pan);audio[i:j,1]+=sig*np.sqrt(pan)
# Harmonies for successive two-bar phrases.
chords=[['C3','E3','G3'],['C3','E3','G3'],['G2','B2','D3'],['C3','E3','G3'],['F2','A2','C3'],['C3','E3','G3'],['F2','A2','C3'],['C3','E3','G3'],['G2','B2','D3'],['C3','E3','G3'],['G2','B2','D3'],['C3','E3','G3']]
for v in range(2):
 start=intro+v*verse;trans=0 if v==0 else 2;t=start
 for note,d in phrase:
  add(note,t,d*beat+.6,.16 if v==0 else .14,'bell',.40 if v==0 else .60,trans)
  if v==1:add(note,t,d*beat+.3,.025,'pad',.35,trans-12)
  t+=d*beat
 for bar in range(int(np.ceil(units/6))):
  chord=chords[min(bar//2,len(chords)-1)];bs=start+bar*6*beat
  for ix,note in enumerate(chord):add(note,bs,6*beat+.7,.026,'pad',.25+ix*.25,trans)
  for k in range(6):add(chord[[0,1,2,1,2,1][k]],bs+k*beat,beat*2,.045,'pluck',.30+k*.07,trans+12)
for ix,note in enumerate(['C3','E3','G3']):add(note,0,intro+.7,.028,'pad',.25+ix*.25)
for k,note in enumerate(['C5','E5','G5','E5']):add(note,k*3*beat,2,.09,'bell',.35+k*.1)
# A few quiet room reflections; finite tail and fade make a gentle loop boundary.
for delay,level in [(.12,.12),(.24,.08),(.39,.04)]:
 shift=int(delay*SR);audio[shift:]+=audio[:-shift]*level
peak=float(np.abs(audio).max());audio*=.30/max(peak,.001);fade=int(SR*1.5);audio[:fade]*=np.linspace(0,1,fade)[:,None];audio[-fade:]*=np.linspace(1,0,fade)[:,None]
p=Path(__file__).resolve().parent/'silent_night_village.wav'
with wave.open(str(p),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((audio*32767).astype('<i2').tobytes())
assert np.isfinite(audio).all() and np.abs(audio).max()<1
print(json.dumps({'seconds':round(len(audio)/SR,2),'bytes':p.stat().st_size,'peak':float(np.abs(audio).max()),'rms':float(np.sqrt(np.mean(audio**2)))},indent=2))
