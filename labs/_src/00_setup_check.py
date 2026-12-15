# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14.4", "linearmodels>=6.0", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Setup check
#
# Run this once before Day 1. It imports every library the labs use, reads the data of a
# municipal services authority (the case organisation) and runs one small estimate. No model is called and nothing is
# downloaded besides the Python libraries.

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-406.git"
    if not Path("/content/ds-406").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-406"], check=True)
    os.chdir("/content/ds-406/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("municipal.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

# %%
import importlib

missing = []
for name in ["numpy", "pandas", "scipy", "statsmodels", "linearmodels", "matplotlib"]:
    try:
        m = importlib.import_module(name)
        print(f"✅ {name} {getattr(m, '__version__', '')}")
    except ImportError:
        missing.append(name)
        print(f"❌ {name} is missing")
print("Python", sys.version.split()[0])

# %%
import municipal as U

pan, off = U.panel(), U.offices()
print(f"{len(off)} offices, {pan.week.nunique()} weeks, {len(pan):,} panel rows")
ow = U.office_week()
est = U.aggregate(U.att_gt(ow))
print(f"The drafting assistant's effect on officer minutes per decision, staggered estimate: {est:.2f}")
U.check(not missing and len(off) == 24 and -12 < est < -2, "ready for Day 1")
