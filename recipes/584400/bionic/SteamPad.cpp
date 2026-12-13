#include <SDL.h>
#include <cstdlib>
#include <cstdio>
#include <unistd.h>

// One little-endian action mask per change, from the guest Steam client.
namespace RSDK {
void DroidDeckSteamPad()
{
    static int fd = getenv("DD_ACTION_FD") ? atoi(getenv("DD_ACTION_FD")) : -1;
    if (fd < 3)
        return;
    static SDL_Joystick *pad = nullptr;
    if (!pad) {
        int id = SDL_JoystickAttachVirtual(SDL_JOYSTICK_TYPE_GAMECONTROLLER, SDL_CONTROLLER_AXIS_MAX,
                                           SDL_CONTROLLER_BUTTON_MAX, 0);
        if (id >= 0)
            pad = SDL_JoystickOpen(id);
        if (!pad) {
            fprintf(stderr, "Steam Input virtual pad unavailable: %s\n", SDL_GetError());
            close(fd);
            fd = -1;
            return;
        }
        fprintf(stderr, "Steam Input virtual pad connected\n");
    }
    constexpr SDL_GameControllerButton buttons[] = {
        SDL_CONTROLLER_BUTTON_DPAD_UP, SDL_CONTROLLER_BUTTON_DPAD_DOWN,
        SDL_CONTROLLER_BUTTON_DPAD_LEFT, SDL_CONTROLLER_BUTTON_DPAD_RIGHT,
        SDL_CONTROLLER_BUTTON_A, SDL_CONTROLLER_BUTTON_B, SDL_CONTROLLER_BUTTON_X,
        SDL_CONTROLLER_BUTTON_Y, SDL_CONTROLLER_BUTTON_START
    };
    Uint16 mask = 0;
    // Keep quick taps visible for at least one game frame.
    auto count = read(fd, &mask, sizeof(mask));
    if (count < 0)
        return;
    if (count != sizeof(mask)) {
        close(fd);
        fd = -1;
        mask = 0;
    }
    for (unsigned i = 0; i < SDL_arraysize(buttons); ++i)
        SDL_JoystickSetVirtualButton(pad, buttons[i], (mask >> i) & 1);
}
} // namespace RSDK
