#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
# Flutter Clean Architecture Generator — Local macOS/Linux Build Script
# Produces:  dist/FlutterCleanArchGenerator
# ─────────────────────────────────────────────────────────────────────────────
set -e

echo "[BUILD] Flutter Clean Architecture Generator"

# ---------- check Python ----------
if ! command -v python3 &>/dev/null; then
    echo "[ERROR] python3 not found."
    exit 1
fi

# ---------- install deps ----------
echo "[1/3] Installing dependencies..."
pip3 install -r requirements-build.txt -q

# ---------- clean ----------
echo "[2/3] Cleaning previous build..."
rm -rf build dist/FlutterCleanArchGenerator

# ---------- build ----------
echo "[3/3] Building executable..."
pyinstaller flutter_clean_arch_generator.spec --noconfirm

echo ""
echo "[OK] Build complete! → dist/FlutterCleanArchGenerator"
