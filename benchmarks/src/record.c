#include <stddef.h>
#include <stdint.h>
/* Original synthetic record decoder. Not a production protocol. */
int decode_record(const uint8_t *buf, size_t len, uint16_t *value) {
    if (!buf || !value || len != 4) return -1;
    if (buf[0] != 0x52 || buf[1] != 0x01) return -2;
    *value = (uint16_t)((uint16_t)buf[2] | ((uint16_t)buf[3] << 8));
    return 0;
}
int main(void) {
    uint8_t valid[] = {0x52, 0x01, 0x34, 0x12};
    uint8_t invalid[] = {0x53, 0x01, 0, 0};
    uint16_t out = 0;
    if (decode_record(valid, sizeof valid, &out) || out != 0x1234) return 1;
    if (decode_record(invalid, sizeof invalid, &out) != -2) return 2;
    if (decode_record(valid, 3, &out) != -1) return 3;
    return 0;
}
