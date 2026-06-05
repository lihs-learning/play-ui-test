#!/usr/bin/bash
set -e

# Build all workspace members and output to dist/
uv build --all

# Package wheels + install.sh for deployment
zip -r novel-crawler.zip dist install.sh
