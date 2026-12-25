import subprocess, sys
S = '/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'; R = sys.argv[1]
try:
    for x in ['cc/clean-coaching.py', 'box/booster-boxes.py', 'fc/clean-french.py', 'fc/french-courses.py', 'fc/review-fixes.py', 'sf/score-faq.py', 'fc/trainer-detail.py', 'fc/keep-ielts-trainers.py']:
        subprocess.run([sys.executable, '-I', S + x, R], check=True)
except Exception as e:  # never publish half of it
    subprocess.run(['git', '-C', R, 'checkout', '-q', '.']); print('FAILED', e); sys.exit(1)
