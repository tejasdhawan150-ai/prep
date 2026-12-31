"""Canada page only."""
import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try: subprocess.run(['bash', S + 'cb/canada.sh', R], check=True)
except Exception as e:
    subprocess.run(['git', '-C', R, 'checkout', '-q', '.']); print('FAILED', e); sys.exit(1)
