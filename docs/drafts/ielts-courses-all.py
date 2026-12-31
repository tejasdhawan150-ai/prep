"""All IELTS course changes of 30 December 2026 in one run (HELD until the owner says yes).
Usage: python3 ielts-courses-all.py <site folder>   (clean copy of main)"""
import subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__))
for f in ('no-class-recordings','live-coaching-box','ielts-live-price','ielts-mocks-booster','live-coaching-22-hours','prices-abroad'):
    print('==',f,flush=True)
    subprocess.run([sys.executable,'-I',os.path.join(H,f+'.py'),sys.argv[1]],check=True)
