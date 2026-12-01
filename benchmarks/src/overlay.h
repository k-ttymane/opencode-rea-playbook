#ifndef OVERLAY_H
#define OVERLAY_H
#include <stdint.h>
unsigned refresh_interval_ms(int economy);
int should_update(uint32_t now, uint32_t last, int economy);
unsigned animation_alpha(uint32_t elapsed_ms);
#endif
