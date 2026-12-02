# -----------------------------------------------------------------------------
# Copyright (c) 2009-2016 Nicolas P. Rougier. All rights reserved.
# Distributed under the (new) BSD License.
# -----------------------------------------------------------------------------
import ctypes.util
import importlib.util
import sys
import types
import unittest
import numpy as np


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

from glumpy.gloo.buffer import VertexBuffer  # noqa: E402
from glumpy.gloo.program import Program  # noqa: E402


class AttributeReassignTest(unittest.TestCase):
    def setUp(self):
        self.vertex = """
        attribute vec2 a_position;
        attribute float a_scale;
        void main() {
            gl_Position = vec4(a_position * a_scale, 0.0, 1.0);
        }
        """
        self.fragment = """
        void main() {
            gl_FragColor = vec4(1.0);
        }
        """

    def test_reassign_same_shape_vec2_array(self):
        signal = np.c_[
            np.linspace(-1, 1, 10), np.linspace(-0.5, 0.5, 10)
        ].astype(np.float32)
        program = Program(self.vertex, self.fragment)
        program["a_position"] = signal
        self.assertEqual(program["a_position"].stride, 8)
        self.assertEqual(len(program["a_position"]), 10)

        updated = signal * 2.0
        program["a_position"] = updated
        np.testing.assert_allclose(program["a_position"], updated)

        program["a_position"][...] = signal
        np.testing.assert_allclose(program["a_position"], signal)

        program["a_position"].base._pending_data = None
        signal[:, 1] = 0.25
        program["a_position"] = signal
        np.testing.assert_allclose(program["a_position"], signal)
        self.assertEqual(program["a_position"].pending_data, (0, signal.nbytes))

    def test_reassign_float_array(self):
        scales = np.linspace(0.5, 1.5, 10).astype(np.float32)
        program = Program(self.vertex, self.fragment)
        program["a_scale"] = scales.copy()
        updated = scales + 1.0
        program["a_scale"] = updated
        np.testing.assert_allclose(program["a_scale"], updated)

        program["a_scale"][...] = scales
        np.testing.assert_allclose(program["a_scale"], scales)

        col_scales = scales[:, np.newaxis].copy()
        expected = (col_scales * 2.0).ravel()
        program2 = Program(self.vertex, self.fragment)
        program2["a_scale"] = col_scales
        program2["a_scale"] = col_scales * 2.0
        np.testing.assert_allclose(program2["a_scale"], expected)

        program_counted = Program(self.vertex, self.fragment, count=10)
        program_counted["a_scale"] = scales
        np.testing.assert_allclose(program_counted["a_scale"].ravel(), scales)

    def test_reassign_after_structured_vertex_buffer(self):
        signal = np.arange(20, dtype=np.float32).reshape(10, 2)
        buf = signal.ravel().view([("a_position", np.float32, 2)]).view(VertexBuffer)
        program = Program(self.vertex, self.fragment)
        program["a_position"] = buf
        updated = signal + 5.0
        program["a_position"] = updated
        np.testing.assert_allclose(program["a_position"]["a_position"], updated)


if __name__ == "__main__":
    unittest.main()
