#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include <numpy/arrayobject.h>

static PyObject* scale_array(PyObject* self, PyObject* args) {
    PyArrayObject *obj;
    double factor;

    // 1. Parse arguments: "O!" ensures the first arg is a NumPy array type
    if (!PyArg_ParseTuple(args, "O!d", &PyArray_Type, &obj, &factor)) {
        return NULL;
    }

    // 2. Get the underlying data pointer and metadata
    // We assume double (float64) here for simplicity
    double *data = (double*)PyArray_DATA(obj);
    npy_intp size = PyArray_SIZE(obj);

    // 3. Perform the C-speed operation
    for (npy_intp i = 0; i < size; i++) {
        data[i] *= factor;
    }

    // 4. Return None (the array was modified in-place)
    Py_RETURN_NONE;
}

// Module definition boilerplate
static PyMethodDef MyMethods[] = {
    {"scale_array", scale_array, METH_VARARGS, "Scales a numpy array in-place"},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef mymodule = {
    PyModuleDef_HEAD_INIT, "lpjml_c_interface", NULL, -1, MyMethods
};

PyMODINIT_FUNC PyInit_lpjml_c_interface(void) {
    import_array(); // CRITICAL: Initializes the NumPy C-API
    return PyModule_Create(&mymodule);
}

