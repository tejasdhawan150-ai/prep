"""CELPIP course page without the test-fee part, and PTE Australia page about classes only."""
import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try:
    for x in ('E', 'B'): subprocess.run([sys.executable, '-I', S + f'cp/{x}/page.py', R], check=True)
except Exception as e:
    subprocess.run(['git', '-C', R, 'checkout', '-q', '.']); subprocess.run(['git', '-C', R, 'clean', '-fdq']); print('FAILED', e); sys.exit(1)
