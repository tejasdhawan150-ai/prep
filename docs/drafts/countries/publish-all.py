"""All five country pages, then the small live fixes."""
import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try:
    subprocess.run(['bash', S + 'cp/all.sh', R], check=True); subprocess.run([sys.executable, '-I', S + 'cp/small-fixes.py', R], check=True)
except Exception as e:  # never publish half of it
    subprocess.run(['git', '-C', R, 'checkout', '-q', '.']); subprocess.run(['git', '-C', R, 'clean', '-fdq']); print('FAILED', e); sys.exit(1)
