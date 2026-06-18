import sys, subprocess
try:
    import fitz
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pymupdf"])
    import fitz
d = fitz.open(r"C:\Users\User\family-center\family-center-business-plan.pdf")
print("pages", d.page_count)
pages = sorted(set([0, 1, min(3, d.page_count-1), min(6, d.page_count-1)]))
for i in pages:
    d[i].get_pixmap(dpi=90).save(rf"C:\Users\User\family-center\listing\verify_p{i}.png")
    print("rendered page", i)
