set -e; mkdir -p out; sw_vers; xcrun --show-sdk-version
swiftc -parse-as-library -O -target arm64-apple-macos15.0 toolbar.swift -o sample
for a in "glass light" "glass dark" "plain light" "plain dark"; do ./sample $a & p=$!; sleep 6; screencapture -x "out/${a/ /-}.png"; kill $p; sleep 1; done
