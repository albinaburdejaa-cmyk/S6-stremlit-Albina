import subprocess
import sys
import os

# Set environment variable to skip Streamlit welcome email prompt
os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'

# Run streamlit hello
subprocess.run([
    sys.executable, '-m', 'streamlit', 'hello',
    '--logger.level=off'
])
