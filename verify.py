"""Run the exact-rank certificates and the optional generic-point calculation."""
from pathlib import Path
import sys
from subprocess import run
base=Path(__file__).resolve().parent
if __name__=='__main__':
 if not __debug__:raise RuntimeError("Use ordinary Python with assertions enabled.")
 tasks=['rank/verify_units.py','generate.py','arith/verify_orbits.py','geometric.py','check_constants.py',
        'splits.py','certificate.py','rank/period/vari.py']
 if sys.argv[1:]==['--basis']: tasks=['certificate.py']
 elif sys.argv[1:]==['--quick']: tasks=tasks[:2]
 elif sys.argv[1:]: raise SystemExit('Use verify.py [--quick | --basis]')
 for name in tasks:
  print('Running',name,flush=True)
  if name=='geometric.py': print('The arithmetic 58 in the legacy refinement is an intermediate bound. The double quintic is counted once in splits.py.',flush=True)
  f=base/name
  run([sys.executable,'-B','-u',str(f)],cwd=f.parent,check=True)
 print('PASS.',len(tasks),'programs completed.')
