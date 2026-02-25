from setuptools import setup, Extension
import numpy

ext = Extension(
    'lpjml_c_interface',
    sources=['lpjml_c_interface.c'],
    include_dirs=[numpy.get_include()] # Tells compiler where numpy/arrayobject.h is
)

setup(name='lpjml_c_interface', ext_modules=[ext])

# python setup.py build_ext --inplace
