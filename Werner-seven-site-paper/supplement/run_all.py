from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
for name in ['verify_projector_odd_cut.py', 'verify_antisymmetric_fiber.py', 'verify_joint_residual.py', 'verify_nested_fiber.py']:
    subprocess.run([sys.executable,str(base/name)],cwd=base,check=True)
from verify_joint_residual import FIBERS, P
from verify_nested_fiber import LEVELS, ROOT
assert P == ROOT and FIBERS[1] == (1, LEVELS[0])
