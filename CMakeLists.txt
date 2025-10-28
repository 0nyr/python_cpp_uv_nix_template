cmake_minimum_required(VERSION 3.18)
project(nyr_bindings)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find required packages
find_package(pybind11 REQUIRED)

# Add the C++ sources
set(SOURCES
    src/cpp/main.cpp
)

# Create the pybind11 module
pybind11_add_module(nyr_cpp ${SOURCES} src/cpp/bindings.cpp)

# Set properties for the module
set_target_properties(nyr_cpp PROPERTIES
    CXX_VISIBILITY_PRESET "hidden"
    VISIBILITY_INLINES_HIDDEN YES
)

target_include_directories(nyr_cpp PRIVATE src/cpp)

# Compiler-specific options
target_compile_definitions(nyr_cpp PRIVATE VERSION_INFO=${EXAMPLE_VERSION_INFO})

# Install target - copy to Python package directory
install(TARGETS nyr_cpp DESTINATION src/python/example_package)