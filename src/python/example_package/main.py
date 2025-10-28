def main():
    """
    Entry point for example-package.
    """
    print("Hello-World from example-package!")
    
    # Try to use C++ functions
    try:
        from example_package.nyr_cpp import hello_world, fast_pow, fast_pow_float, fast_pow_long
        
        print("\n--- Testing C++ functions from Python ---")
        
        # Test hello_world function
        hello_world("from Python calling C++")
        
        # Test fast_pow function variants
        result = fast_pow(2.0, 10)
        print(f"fast_pow(2.0, 10) = {result}")
        
        result_float = fast_pow_float(3.0, 5)
        print(f"fast_pow_float(3.0, 5) = {result_float}")
        
        result_long = fast_pow_long(1.5, 20)
        print(f"fast_pow_long(1.5, 20) = {result_long}")
        
        # Test edge cases
        print(f"fast_pow(5.0, 0) = {fast_pow(5.0, 0)}")  # Should be 1.0
        print(f"fast_pow(2.0, -3) = {fast_pow(2.0, -3)}")  # Should be 0.125
        
        print("--- C++ functions tested successfully! ---")
        
    except ImportError as e:
        print(f"Error: C++ module not available: {e}")
        print("Please build the C++ extension first using CMake.")


if __name__ == "__main__":
    main()
