"""Check the distributed English MP4 against the chapter and narration records."""
from pathlib import Path
from chapters import timing, cards
from master import srt
import av, numpy as np
import subprocess as sp, sys, json, hashlib
from fractions import Fraction

file=Path(sys.argv[1])
meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_chapters','-show_streams','-of','json',str(file)]))
assert len(meta['chapters'])==len(cards)==len(timing)==44
for chapter,card,entry in zip(meta['chapters'],cards,timing):
    assert card[0]==chapter['tags']['title']
    assert float(chapter['start_time'])==entry['start']
    assert float(chapter['end_time'])==entry['start']+entry['duration']
duration=sum(t['duration'] for t in timing)
counts=np.cumsum([0]+[len(t['cuts'])-1 for t in timing])
v,a,s=meta['streams'][:3]
assert v['codec_name']=='h264' and (v['width'],v['height'])==(1920,1080)
assert v['avg_frame_rate']==v['r_frame_rate']=='60/1'
assert float(v['duration'])==float(a['duration'])==duration
assert a['tags']['language']==s['tags']['language']=='eng'
assert a['codec_name']=='aac' and s['codec_name']=='mov_text'
captions=Path('voice/en.srt').read_text()
assert captions==srt(json.load(open('voice/cues.json')))
sub=sp.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:s:0','-f','srt','-']).decode()
assert sub.split()==captions.split()
sp.run(['ffmpeg','-v','error','-xerror','-i',str(file),'-map','0:a','-f','null','-'],check=True)
windows=[]
for k,entry in enumerate(timing):
    for j,(x,y) in enumerate(zip(entry['cuts'],entry['cuts'][1:])):
        windows.append((round((entry['start']+x)*60),round((entry['start']+y)*60),k,j))
changes=np.zeros(len(windows),dtype=int)
holds=np.zeros(len(windows),dtype=int)
index=0
longest=repeat=0
previous=None
with av.open(str(file)) as container:
    stream=container.streams.video[0]
    stream.cctx.thread_type='AUTO'
    for frame_id,frame in enumerate(container.decode(stream)):
        assert frame.pts*frame.time_base==Fraction(frame_id,60)
        if frame_id>=windows[index][1]:
            index+=1
        plane=frame.planes[0]
        luma=np.frombuffer(plane,dtype=np.uint8,count=plane.line_size*1080).reshape(1080,-1)[:,:1920]
        # Inspect the image itself rather than inferring movement from the header.
        sample=luma[::3,::3]
        if previous is not None and np.array_equal(previous,sample):
            repeat+=1
            longest=max(longest,repeat)
            holds[index]=max(holds[index],repeat)
        else:
            repeat=0
            changes[index]+=1
        previous=sample.copy()
assert frame_id+1==duration*60 and index==len(windows)-1
assert changes.min()>0
print(json.dumps(dict(duration_s=duration,frames=frame_id+1,frame_rate=60,chapters=44,
    captions=len(captions.strip().split('\n\n')),segments_with_changes=int((changes>0).sum()),
    same_sampled_luma_as_previous=frame_id+1-int(changes.sum()),
    longest_run_of_unchanged_transitions=longest,
    chapter_statistics=[dict(start_s=t["start"], duration_s=t["duration"],
        sampled_changes=int(changes[counts[i]:counts[i+1]].sum()), longest_steady_run=int(holds[counts[i]:counts[i+1]].max()))
        for i,t in enumerate(timing)],
    sha256=hashlib.file_digest(file.open('rb'),'sha256').hexdigest()),indent=2))
