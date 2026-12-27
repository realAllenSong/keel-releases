# build: makes Sample.app; look: opens it four ways and takes pictures
set -e
if [ "$1" = build ]; then
  xcrun --show-sdk-version; mkdir -p Sample.app/Contents/MacOS; swiftc -parse-as-library -O -target arm64-apple-macos15.0 toolbar.swift -o Sample.app/Contents/MacOS/Sample
  /usr/libexec/PlistBuddy -c "Add :CFBundleExecutable string Sample" -c "Add :CFBundleIdentifier string test.sample.toolbar" -c "Add :CFBundlePackageType string APPL" -c "Add :NSPrincipalClass string NSApplication" -c "Add :LSMinimumSystemVersion string 15.0" Sample.app/Contents/Info.plist
  codesign -s - --force Sample.app; ditto -c -k --keepParent Sample.app Sample.zip
else
  mkdir -p out; sw_vers; ditto -x -k Sample.zip .
  for a in "glass light" "glass dark" "plain light" "plain dark"; do open -n Sample.app --args $a; sleep 6; screencapture -x "out/${a/ /-}.png"; pkill -x Sample; sleep 1; done
fi
