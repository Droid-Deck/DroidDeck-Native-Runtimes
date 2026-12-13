#!/bin/sh
# Run in a no-proot DroidDeck session from the unpacked, guest-private folder.
set -eu
: "${DDNATV_ROOT:?requires a DroidDeck no-proot session}"
case "$PWD" in
    /tmp/*|/root/*) runtime=$DDNATV_ROOT$PWD ;;
    "$DDNATV_ROOT"/*) runtime=$PWD ;;
    *) echo "Use a private guest directory under /tmp or /root" >&2; exit 1 ;;
esac
mkdir -p state
export DISPLAY=${RAPTOR_DISPLAY:-:1}
unset LD_PRELOAD LD_LIBRARY_PATH
exec /system/bin/sh -c '
    cd "$1/state" || exit 1
    export PATH=/system/bin HOME="$1/state" TMPDIR="$2/tmp"
    export SDL_VIDEODRIVER=x11 SDL_RENDER_DRIVER=software
    export LD_LIBRARY_PATH="$1/lib:/system/lib64"
    if [ -f "$1/lib/libc++_shared.so" ]; then
        export LD_PRELOAD="$1/lib/libc++_shared.so"
    fi
    exec /system/bin/linker64 "$1/sdl-host"
' raptor "$runtime" "$DDNATV_ROOT"
