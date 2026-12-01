//Colored triangles can still be used with glBindTexture(nullptr)
//#define TEXTURE_SUPPORT

// If drawing a texture with transparency, the transparent color needs to be this
#define TEXTURE_TRANSPARENT_COLOR 0x0000

//Warning, this is slower than textured rendering!
//#define INTERPOLATE_COLORS

//#define WIREFRAME_MODE

//If disabled, triangles partially behind the CLIP_PLANE will be discarded
#define Z_CLIPPING

//If some geometry inaccuracies annoy you, enable this.
//It's a bit slower though.
//#define BETTER_PERSPECTIVE

//Print "FPS: <fps>\n" to stdout every second
//#define FPS_COUNTER

#if defined(TEXTURE_SUPPORT) && defined(INTERPOLATE_COLORS)
#error "Colors and textures cannot be used simultaneously!"
#endif

#define CLIP_PLANE 25

#define MATRIX_STACK_SIZE 10
