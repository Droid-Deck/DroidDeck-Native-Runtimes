#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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

int main(int argc, char **argv)
{
    void *lib = dlopen("libraptor.so", RTLD_NOW);
    if (!lib) {
        fprintf(stderr, "%s\n", dlerror());
        return 1;
    }
    int (*entry)(int, char **) = dlsym(lib, "SDL_main");
    void (*ready)(void) = dlsym(lib, "SDL_SetMainReady");
    if (!entry || !ready)
        return 2;
    ready();
    return entry(argc, argv);
}
