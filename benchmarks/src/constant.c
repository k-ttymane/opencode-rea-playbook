/* Synthetic fixture; not derived from a third-party binary. */
__attribute__((noinline)) int get_target_fps(void) { return 60; }
int main(void) { return get_target_fps() == 60 ? 0 : 1; }
