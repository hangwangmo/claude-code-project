#!/usr/bin/env bash
# src/starfront.html(조각 원본)에서 단독 실행 파일 StarFront.html을 만든다.
set -euo pipefail
cd "$(dirname "$0")"
sed '1,/^<script>/d;/^<\/script>/,$d' src/starfront.html > /tmp/starfront-chk.js
node --check /tmp/starfront-chk.js
{
  printf '<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
  sed -n '1,/^<\/style>/p' src/starfront.html
  printf '</head>\n<body>\n'
  sed '1,/^<\/style>/d' src/starfront.html
  printf '</body>\n</html>\n'
} > StarFront.html
echo "built StarFront.html"
