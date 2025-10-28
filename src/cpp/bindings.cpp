#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include "main.h"

namespace py = pybind11;

PYBIND11_MODULE(nyr_cpp, m) {
    m.doc() = "nyr C++ module with fast mathematical functions";
    
    // Bind the hello_world function
    m.def("hello_world", &nyr::hello_world, 
          py::arg("message") = "from C++",
          "Say hello with a custom message");
    
    // Bind the fast_pow function with explicit instantiations
    m.def("fast_pow", &nyr::fast_pow<double, int>, 
          py::arg("base"), py::arg("exp"),
          "Fast exponentiation using exponentiation by squaring (double, int)");
    
    m.def("fast_pow_float", &nyr::fast_pow<float, int>, 
          py::arg("base"), py::arg("exp"),
          "Fast exponentiation using exponentiation by squaring (float, int)");
    
    m.def("fast_pow_long", &nyr::fast_pow<double, long>, 
          py::arg("base"), py::arg("exp"),
          "Fast exponentiation using exponentiation by squaring (double, long)");
}