cmake_minimum_required(VERSION 3.24)
project(MemBridge LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

option(MEMBRIDGE_ENABLE_CUDA "Enable CUDA components" OFF)

add_library(membridge_cpp STATIC cpp/src/placeholder.cpp)
target_include_directories(membridge_cpp PUBLIC cpp/include)

add_executable(membridge_bench cpp/tools/bench_placeholder.cpp)
target_link_libraries(membridge_bench PRIVATE membridge_cpp)

if(MEMBRIDGE_ENABLE_CUDA)
  enable_language(CUDA)
  message(STATUS "CUDA path enabled for future prototypes")
endif()
