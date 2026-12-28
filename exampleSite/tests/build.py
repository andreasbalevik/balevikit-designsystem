"""Build to an empty directory so old pages cannot mask broken links."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

with TemporaryDirectory() as dest:
    subprocess.run(["npm", "run", "build", "--", "--destination", dest], check=True)
    subprocess.run([sys.executable, Path(__file__).with_name("check.py"), dest], check=True)
    subprocess.run([sys.executable, Path(__file__).with_name("contact_email.py"), dest], check=True)
    subprocess.run([sys.executable, Path(__file__).with_name("link_compositions.py"), dest], check=True)
    subprocess.run([sys.executable, Path(__file__).with_name("pattern_docs.py"), dest], check=True)

subprocess.run([sys.executable, Path(__file__).with_name("sections.py")], check=True)
