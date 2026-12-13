add_executable(RetroEngine ${RETRO_FILES} platforms/SteamPad.cpp)
set_source_files_properties(RSDKv5/main.cpp PROPERTIES COMPILE_DEFINITIONS SDL_MAIN_HANDLED)
set(RETRO_SUBSYSTEM SDL2)
target_include_directories(RetroEngine PRIVATE
    ${DD_ROOT}/include ${DD_ROOT}/include/SDL2
    dependencies/android/libogg/include dependencies/android/libtheora/include)
target_link_libraries(RetroEngine ${DD_ROOT}/usr/lib/libSDL2-2.0.so
    ${DD_ROOT}/usr/lib/libogg.so ${DD_ROOT}/usr/lib/libtheoradec.so log dl)
