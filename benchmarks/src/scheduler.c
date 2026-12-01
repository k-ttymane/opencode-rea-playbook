#include "overlay.h"
unsigned refresh_interval_ms(int economy) { return economy ? 100u : 16u; }
int should_update(uint32_t now, uint32_t last, int economy) {
    return (uint32_t)(now-last) >= refresh_interval_ms(economy);
}
unsigned animation_alpha(uint32_t elapsed_ms) {
    return elapsed_ms >= 250u ? 0u : 255u - (elapsed_ms * 255u / 250u);
}
