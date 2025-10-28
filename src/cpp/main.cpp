#include "main.h"
#include <iostream>
#include <string>

namespace nyr {

void hello_world(std::string message) {
    std::clog << "Hello, World: " << message << "!\n";
}

} // namespace nyr