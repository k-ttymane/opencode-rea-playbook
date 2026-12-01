#include "overlay.h"
struct overlay { uint32_t last; unsigned updates; unsigned opacity; };
typedef int (*gate_fn)(uint32_t, uint32_t, int);
static gate_fn volatile update_gate = should_update;
__attribute__((noinline)) void overlay_event(struct overlay *state, uint32_t now, uint32_t elapsed, int economy) {
    state->opacity = animation_alpha(elapsed);
    if (update_gate(now, state->last, economy)) {
        state->last = now;
        state->updates++;
    }
}
int main(void) {
    struct overlay s = {0, 0, 0};
    overlay_event(&s, 15, 10, 0);
    if (s.updates != 0) return 1;
    overlay_event(&s, 16, 250, 0);
    if (s.updates != 1 || s.opacity != 0) return 2;
    overlay_event(&s, 115, 0, 1);
    if (s.updates != 1) return 3;
    overlay_event(&s, 116, 0, 1);
    if (s.updates != 2 || s.opacity != 255) return 4;
    return 0;
}
