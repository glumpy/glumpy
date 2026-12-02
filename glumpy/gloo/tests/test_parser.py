# -----------------------------------------------------------------------------
# Copyright (c) 2009-2016 Nicolas P. Rougier. All rights reserved.
# Distributed under the (new) BSD License.
# -----------------------------------------------------------------------------
import ctypes.util
import importlib.util
import sys
import types
import unittest


def _install_headless_stubs():
    """Install minimal module stubs when optional GL/native dependencies are absent."""
    if importlib.util.find_spec("OpenGL") is None and "OpenGL" not in sys.modules:
        opengl = types.ModuleType("OpenGL")
        opengl.ERROR_ON_COPY = True
        plugins = types.ModuleType("OpenGL.plugins")
        plugins.FormatHandler = lambda *args, **kwargs: None
        contextdata = types.ModuleType("OpenGL.contextdata")
        contextdata.getContext = lambda *args: None
        contextdata.cleanupContext = lambda *args: None
        gl_mod = types.ModuleType("OpenGL.GL")
        gl_consts = (
            "GL_ACTIVE_ATTRIBUTES",
            "GL_ACTIVE_UNIFORMS",
            "GL_ARRAY_BUFFER",
            "GL_BLEND",
            "GL_BOOL",
            "GL_BOOL_VEC2",
            "GL_BOOL_VEC3",
            "GL_BOOL_VEC4",
            "GL_BYTE",
            "GL_CLAMP_TO_EDGE",
            "GL_COLOR_ATTACHMENT0",
            "GL_COMPILE_STATUS",
            "GL_DEPTH_ATTACHMENT",
            "GL_DEPTH_COMPONENT",
            "GL_DEPTH_COMPONENT16",
            "GL_DYNAMIC_DRAW",
            "GL_ELEMENT_ARRAY_BUFFER",
            "GL_FALSE",
            "GL_FLOAT",
            "GL_FLOAT_MAT2",
            "GL_FLOAT_MAT3",
            "GL_FLOAT_MAT4",
            "GL_FLOAT_VEC2",
            "GL_FLOAT_VEC3",
            "GL_FLOAT_VEC4",
            "GL_FRAGMENT_SHADER",
            "GL_FRAMEBUFFER",
            "GL_FRAMEBUFFER_COMPLETE",
            "GL_FRAMEBUFFER_INCOMPLETE_ATTACHMENT",
            "GL_FRAMEBUFFER_INCOMPLETE_DIMENSIONS",
            "GL_FRAMEBUFFER_INCOMPLETE_FORMATS",
            "GL_FRAMEBUFFER_INCOMPLETE_MISSING_ATTACHMENT",
            "GL_FRAMEBUFFER_UNSUPPORTED",
            "GL_GEOMETRY_INPUT_TYPE_EXT",
            "GL_GEOMETRY_OUTPUT_TYPE_EXT",
            "GL_GEOMETRY_SHADER",
            "GL_GEOMETRY_SHADER_EXT",
            "GL_GEOMETRY_VERTICES_OUT_EXT",
            "GL_INT",
            "GL_INT_VEC2",
            "GL_INT_VEC3",
            "GL_INT_VEC4",
            "GL_LINEAR",
            "GL_LINES",
            "GL_LINE_LOOP",
            "GL_LINE_STRIP",
            "GL_LINK_STATUS",
            "GL_LUMINANCE",
            "GL_LUMINANCE_ALPHA",
            "GL_NEAREST",
            "GL_ONE_MINUS_SRC_ALPHA",
            "GL_PACK_ALIGNMENT",
            "GL_POINTS",
            "GL_POINT_SPRITE",
            "GL_R32F",
            "GL_RED",
            "GL_RENDERBUFFER",
            "GL_RG",
            "GL_RG32F",
            "GL_RGB",
            "GL_RGB32F",
            "GL_RGB565",
            "GL_RGB5_A1",
            "GL_RGBA",
            "GL_RGBA32F",
            "GL_RGBA4",
            "GL_SAMPLER_1D",
            "GL_SAMPLER_2D",
            "GL_SAMPLER_3D",
            "GL_SAMPLER_CUBE",
            "GL_SHORT",
            "GL_SRC_ALPHA",
            "GL_STENCIL_ATTACHMENT",
            "GL_STENCIL_INDEX",
            "GL_STENCIL_INDEX8",
            "GL_TEXTURE0",
            "GL_TEXTURE_1D",
            "GL_TEXTURE_2D",
            "GL_TEXTURE_3D",
            "GL_TEXTURE_CUBE_MAP",
            "GL_TEXTURE_CUBE_MAP_NEGATIVE_X",
            "GL_TEXTURE_CUBE_MAP_NEGATIVE_Y",
            "GL_TEXTURE_CUBE_MAP_NEGATIVE_Z",
            "GL_TEXTURE_CUBE_MAP_POSITIVE_X",
            "GL_TEXTURE_CUBE_MAP_POSITIVE_Y",
            "GL_TEXTURE_CUBE_MAP_POSITIVE_Z",
            "GL_TEXTURE_MAG_FILTER",
            "GL_TEXTURE_MIN_FILTER",
            "GL_TEXTURE_WRAP_R",
            "GL_TEXTURE_WRAP_S",
            "GL_TEXTURE_WRAP_T",
            "GL_TRIANGLES",
            "GL_TRIANGLE_FAN",
            "GL_TRIANGLE_STRIP",
            "GL_TRUE",
            "GL_UNPACK_ALIGNMENT",
            "GL_UNSIGNED_BYTE",
            "GL_UNSIGNED_INT",
            "GL_UNSIGNED_SHORT",
            "GL_VERTEX_PROGRAM_POINT_SIZE",
            "GL_VERTEX_SHADER",
        )
        gl_funcs = (
            "glActiveTexture",
            "glAttachShader",
            "glBindBuffer",
            "glBindFramebuffer",
            "glBindRenderbuffer",
            "glBindTexture",
            "glBufferData",
            "glBufferSubData",
            "glCheckFramebufferStatus",
            "glCompileShader",
            "glCreateProgram",
            "glCreateShader",
            "glDeleteBuffers",
            "glDeleteFramebuffers",
            "glDeleteProgram",
            "glDeleteRenderbuffers",
            "glDeleteShader",
            "glDeleteTextures",
            "glDetachShader",
            "glDisableVertexAttribArray",
            "glDrawArrays",
            "glDrawElements",
            "glEnableVertexAttribArray",
            "glFramebufferRenderbuffer",
            "glFramebufferTexture2D",
            "glGenBuffers",
            "glGenFramebuffers",
            "glGenRenderbuffers",
            "glGenTextures",
            "glGetActiveAttrib",
            "glGetActiveUniform",
            "glGetAttribLocation",
            "glGetProgramInfoLog",
            "glGetProgramiv",
            "glGetShaderInfoLog",
            "glGetShaderiv",
            "glGetUniformLocation",
            "glLinkProgram",
            "glProgramParameteriEXT",
            "glRenderbufferStorage",
            "glShaderSource",
            "glTexImage1D",
            "glTexImage2D",
            "glTexImage3D",
            "glTexParameterf",
            "glTexParameteri",
            "glTexSubImage1D",
            "glTexSubImage2D",
            "glTexSubImage3D",
            "glUniform1fv",
            "glUniform1i",
            "glUniform1iv",
            "glUniform2fv",
            "glUniform3fv",
            "glUniform4fv",
            "glUniformMatrix2fv",
            "glUniformMatrix3fv",
            "glUniformMatrix4fv",
            "glUseProgram",
            "glVertexAttrib1f",
            "glVertexAttrib2f",
            "glVertexAttrib3f",
            "glVertexAttrib4f",
            "glVertexAttribPointer",
        )
        for idx, name in enumerate(gl_consts, start=0x1000):
            setattr(gl_mod, name, idx)
        for name in gl_funcs:
            setattr(gl_mod, name, lambda *args, **kwargs: None)
        gl_mod.__all__ = list(gl_consts) + list(gl_funcs)
        for mod_name in (
            "OpenGL.GL.EXT",
            "OpenGL.GL.EXT.geometry_shader4",
            "OpenGL.GL.NV",
            "OpenGL.GL.NV.geometry_program4",
            "OpenGL.GL.ARB",
            "OpenGL.GL.ARB.texture_rg",
        ):
            mod = types.ModuleType(mod_name)
            mod.__all__ = []
            sys.modules[mod_name] = mod
        sys.modules["OpenGL"] = opengl
        sys.modules["OpenGL.plugins"] = plugins
        sys.modules["OpenGL.contextdata"] = contextdata
        sys.modules["OpenGL.GL"] = gl_mod

    if (
        ctypes.util.find_library("freetype") is None
        and "glumpy.ext.freetype" not in sys.modules
    ):
        sys.modules["glumpy.ext.freetype"] = types.ModuleType("glumpy.ext.freetype")

    if importlib.util.find_spec("triangle") is None and "triangle" not in sys.modules:
        sys.modules["triangle"] = types.ModuleType("triangle")


_install_headless_stubs()

from glumpy.gloo.parser import get_hooks  # noqa: E402


class ParserHooksTest(unittest.TestCase):
    def test_comparisons_not_matched_as_hooks(self):
        code = """
        void main() {
            if (dist == 0. || dist > radii.y || (mag<1.01 && mag>0.99)) {
                gl_FragColor = vec4(1.0);
            }
            if (a < b.x && c > d) {
                gl_FragColor = vec4(0.0);
            }
            if (x<1.0&&y>2.0) {
                gl_FragColor = vec4(0.5);
            }
        }
        """
        self.assertEqual(get_hooks(code), [])

    def test_valid_hooks_extracted(self):
        code = """
        const float const_a = <hook_1>;
        void main() {
            <hook_3>;
            <hook_4(args)>;
            <hook_5.subhook>;
            <hook_6.subhook(args)>;
            <transform.xscale.forward!(x)>;
            <transform((origin + scale*tangent))>;
        }
        """
        hooks = {name for name, _ in get_hooks(code)}
        self.assertEqual(
            hooks,
            {"hook_1", "hook_3", "hook_4", "hook_5", "hook_6", "transform"},
        )


if __name__ == "__main__":
    unittest.main()
