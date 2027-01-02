"""The whole 2027 update in one go (owner asked on 31 Dec 2026 to publish a day early). Usage: python3 -I publish-early.py <site folder>
Runs covers-2027.py and fee-2027.py; changed pages carry the real publishing date, not 1 January."""
import sys,os,subprocess,runpy
H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]
subprocess.run([sys.executable,'-I',H+'/covers-2027.py',W,H+'/../../assets/img'],check=True)
s=open(H+'/fee-2027.py',encoding='utf-8').read()
assert s.count("\\g<1>1 January 2027'")==1 and s.count("\\g<1>2027-01-01'")==2
s=s.replace("\\g<1>1 January 2027'","\\g<1>31 December 2026'").replace("\\g<1>2027-01-01'","\\g<1>2026-12-31'")
sys.argv=['fee',W]; exec(compile(s,'fee','exec'))
