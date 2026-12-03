"""
Week 5 ECP Post-Implementation Review Plan generator.
The completed DOCX is supplied alongside this script. To regenerate on Windows:
    py -m pip install python-docx
    py create_week5_ecp_review_plan.py
Set OUTPUT_DIR below to your preferred folder.
"""
from pathlib import Path
import shutil

SOURCE = Path(__file__).with_name("Week5_ECP_Post_Implementation_Review_Plan.docx")
OUTPUT_DIR = Path(r"C:\Users\sakshi sansuddi\OneDrive\Desktop\yuva tasks\Week5")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DEST = OUTPUT_DIR / "Week5_ECP_Post_Implementation_Review_Plan.docx"
if not SOURCE.exists():
    raise FileNotFoundError(f"Place the supplied DOCX beside this script: {SOURCE}")
shutil.copy2(SOURCE, DEST)
print(f"Created: {DEST}")
