"""Run with python src/rebuild.py from a clean checkout."""
import os,sys,shutil,subprocess
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
Path('work').mkdir(exist_ok=True)
Path('print/STL').mkdir(exist_ok=True,parents=True)
for source in Path('src/base').glob('*.npz'):
    shutil.copyfile(source, Path('work')/source.name)
py=[sys.executable]
blender=['blender','-b','-t','3','--python-exit-code','1','-P']
for cmd,script in [(py,'seals'),(blender,'ducts'),(blender,'clearance'),(py,'plates')]:
    subprocess.run(cmd+['src/'+script+'.py'],check=True)
