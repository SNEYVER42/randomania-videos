import json,shutil,sys,os
names={'s32':'saturn_yuzer','s33':'su_ayisi','s34':'kedi_mirlama','s35':'esneme','s36':'dunya_tuneli','s37':'okyanus_dibi','s38':'zarf_ab','s39':'anahtar_ab','s40':'mesaj_ab'}
u=json.load(open('/home/claude/replik/urls.json'))
R='/home/claude/randomania-videos'
for k in sys.argv[1:]:
    shutil.copy(f'/home/claude/kb/{k}/out/video.mp4',f'{R}/narr_s/{k}.mp4')
    n=f'{k}_{names[k]}'
    json.dump({'name':n,'audio_url':u[k],'video':f'narr_s/{k}.mp4'},open(f'{R}/jobs/{n}.json','w'))
