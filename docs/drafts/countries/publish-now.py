"""Canada IELTS, Canada CELPIP and UK pages, then the small live fixes. French in Canada (repeats our French pages) and PTE Australia (numbers still to check) stay held."""
import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try:
    for x in ('C', 'E'): subprocess.run([sys.executable, '-I', S + f'cp/{x}/page.py', R], check=True)
    subprocess.run(['bash', S + 'cb/canada.sh', R], check=True); subprocess.run([sys.executable, '-I', S + 'cp/small-fixes.py', R], check=True)
except Exception as e:  # never publish half of it
    subprocess.run(['git', '-C', R, 'checkout', '-q', '.']); subprocess.run(['git', '-C', R, 'clean', '-fdq']); print('FAILED', e); sys.exit(1)
