#!/bin/bash
set -e

echo "Building C++ extension with CMake..."

# Create build directory
mkdir -p build
cd build

# Configure with CMake
cmake ..

# Build the extension
make -j$(nproc)

# Copy the built module to the Python package directory
cp nyr_cpp*.so ../src/python/example_package/

echo "Build completed successfully!"
echo "The C++ extension is now available in the Python package."
echo ""
echo "To test the package, run:"
echo "  python -m example_package.main"