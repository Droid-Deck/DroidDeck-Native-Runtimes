#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef GAME_LIBRARY
#define GAME_LIBRARY "libraptor.so"
#endif

#ifdef PASSAGE_ASSETS
// Passage removes its writable copy before each read from the APK.
// Keep the extracted, read-only originals outside the state directory.
static void *(*open_rw)(const char *, const char *);
void *SDL_RWFromFile(const char *file, const char *mode)
{
    void *result = open_rw(file, mode);
    if (!result && strcmp(mode, "rb") == 0 && !strstr(file, "..") &&
        (!strncmp(file, "graphics/", 9) || !strncmp(file, "music/", 6))) {
        char path[512];
        int n = snprintf(path, sizeof(path), "../assets/%s", file);
        if (n > 0 && (size_t)n < sizeof(path))
            return open_rw(path, mode);
    }
    return result;
}
#endif

// Raptor appends '/' to the pointer it receives. Give it writable storage.
const char *SDL_AndroidGetExternalStoragePath(void)
{
    static char path[4096];
    const char *home = getenv("HOME");
    if (!home || strlen(home) >= sizeof(path) - 256)
        exit(1);
    strcpy(path, home);
    return path;
}

const char *SDL_AndroidGetInternalStoragePath(void)
{
    return SDL_AndroidGetExternalStoragePath();
}

int SDL_AndroidGetExternalStorageState(void)
{
    return 3; // SDL_ANDROID_EXTERNAL_STORAGE_READ | SDL_ANDROID_EXTERNAL_STORAGE_WRITE
}

int main(int argc, char **argv)
{
#ifdef SHARED_HOST
    const char *name = getenv("DD_GAME_LIBRARY");
    if (!name || strncmp(name, "lib", 3) || strchr(name, '/') || !strstr(name, ".so"))
        return 2;
#else
    const char *name = GAME_LIBRARY;
#endif
    void *lib = dlopen(name, RTLD_NOW);
    if (!lib) {
        fprintf(stderr, "%s\n", dlerror());
        return 1;
    }
    int (*entry)(int, char **) = dlsym(lib, "SDL_main");
    void (*ready)(void) = dlsym(lib, "SDL_SetMainReady");
    if (!entry || !ready)
        return 2;
#ifdef PASSAGE_ASSETS
    open_rw = dlsym(lib, "SDL_RWFromFile");
    if (!open_rw)
        return 2;
#endif
    ready();
    return entry(argc, argv);
}
