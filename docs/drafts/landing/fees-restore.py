"""Put the fees page back to exactly the draft the owner saw, with first paragraph C as the only change: python3 -I fees-restore.py <site>
Starts from the page as it was before the new design (commit 1b6a24b) and applies fees.py once."""
import pathlib, subprocess, sys
site = pathlib.Path(sys.argv[1]).resolve(); here = pathlib.Path(__file__).resolve().parent; p = 'ielts-coaching-fees-india/index.html'
(site / p).write_bytes(subprocess.run(['git', '-C', str(here), 'show', '1b6a24b:' + p], check=True, capture_output=True).stdout)
subprocess.run([sys.executable, '-I', '-B', str(here / 'fees.py'), str(site)], check=True)
