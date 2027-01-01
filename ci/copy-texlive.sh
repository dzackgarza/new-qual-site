#!/usr/bin/env bash
# Copy the full TeX Live 2026 tree out of the image named in ci/texlive-image to
# ~/texlive. Installing scheme-full from CTAN fetches some 5,000 packages one by
# one and takes about 20 minutes; the image is one download.
set -euo pipefail
image="$(<"$(dirname "$0")/texlive-image")"
container="$(docker create "$image")"
docker cp "$container:/usr/local/texlive/2026" "$HOME/texlive"
docker rm "$container"
