#include <cmath>

#include "fix.h"
#include "fastmath.h"

#define pi 3.14159265f

#define LUT_SIZE ((FFix(360+90).value)+1)

struct Tables {
    FFix table_sin[LUT_SIZE];

    constexpr Tables() {
        float incr = (1.0 / (1<<FFix::precision)) * (pi/180);

        FFix deg = 0;
        float rad = 0;
        while(deg.value < LUT_SIZE)
        {
            table_sin[deg.value].fromFloat(sinf(rad));
            deg.value++;
            rad += incr;
        }
    }
};

constexpr Tables tables;

void init_fastmath()
{
}

void uninit_fastmath()
{
}

FFix fast_sin(FFix deg)
{	
    return tables.table_sin[deg.value];
}

FFix fast_cos(FFix deg)
{	
    return tables.table_sin[deg.value + FFix(90).value];
}
