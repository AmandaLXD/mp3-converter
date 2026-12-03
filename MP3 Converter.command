#!/bin/bash
# Double-click me to open the MP3 Converter in your browser.
# Close this Terminal window when you're done to stop it.

cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

echo ""
echo "  ==============================================="
echo "     🎧 MP3 CONVERTER"
echo "     Keep this window open while you convert."
echo "  ==============================================="

python3 server.py

# Only reached if the converter stopped or could not start.
echo ""
echo "  ⚠️  The converter has stopped."
echo "  If you did not close it yourself, screenshot this window and send it to the person who shared this app with you."
echo ""
read -p "  Press Enter to close this window."
