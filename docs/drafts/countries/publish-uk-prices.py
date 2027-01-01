"""UK split (IELTS page + new PTE page) and the 15% prices abroad."""
import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try:
    for x in ('cp/G/page.py', 'cp/F/page.py', 'px/prices.py'): subprocess.run([sys.executable, '-I', S + x, R], check=True)
except Exception as e:
    subprocess.run(['git', '-C', R, 'reset', '-q', '--hard']); subprocess.run(['git', '-C', R, 'clean', '-fdq']); print('FAILED', e); sys.exit(1)
