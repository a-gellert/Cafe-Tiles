#!/bin/sh
# Release wasm-web bundle + yandex.zip (index.html at the zip root) for Yandex Games
# through Playgama Bridge. The engine is trimmed by main/game.appmanifest; resource paths are minified.
# usage (from the project root): sh tools/build_yandex.sh
set -e
rm -rf bundle/release
DEFOLD=${DEFOLD:-$([ -d "D:/Programs/Defold" ] && echo "D:/Programs/Defold" || echo "C:/Defold")}
JAVA=$(ls -d "$DEFOLD"/packages/jdk-*/bin/java.exe | tail -1)
JAR=$(ls "$DEFOLD"/packages/defold-*.jar | head -1)
"$JAVA" -cp "$JAR" com.dynamo.bob.Bob --root . --platform wasm-web --architectures wasm-web \
  --variant release --archive --experimental-path-minification --bundle-output bundle/release resolve build bundle
DIR=$(ls -d bundle/release/*/ | head -1)
cp -f main/html5/GameAnalytics.js "${DIR}GameAnalytics.js" 2>/dev/null || true
rm -f yandex.zip
powershell.exe -NoProfile -Command "Compress-Archive -Path '${DIR}*' -DestinationPath 'yandex.zip' -Force"
ls -la yandex.zip
