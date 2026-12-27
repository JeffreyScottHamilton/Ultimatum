# C and C++

Read when the change is in C or C++ code, CMake, or GoogleTest.

## House rules

- Ownership is visible: values first, `unique_ptr` for one owner, `shared_ptr` only when several truly share. Raw pointers and references only observe.
- Rule of zero. If you write one special member, handle all five.
- `const` and `constexpr` by default, `enum class`, `override`, `explicit` on one-argument constructors, `nullptr`, no C casts.
- `std::span` and `std::string_view` for parameters; never store a view that can outlive its data.
- Errors follow the project's choice (exceptions, `expected`, codes). Do not mix them.

## Traps

- Iterators and references into a container after it grows. Lambdas that capture locals by reference and run later.
- Signed overflow and unsigned underflow in sizes; off-by-one in loops counting down.
- `strcpy`, `sprintf`, `system`, and unchecked lengths from files or the network.
- Data shared by threads without a mutex or atomic; use `scoped_lock` for more than one. Always wait on a condition with a predicate.
- Uninitialized members, missing virtual destructors, headers with `using namespace`.

## Build-fix order

1. First compiler error (template errors: read the last "required from here" in your code). 2. Missing include or target link: fix with target-based CMake, not global flags. 3. Linker: undefined means a missing source or library; duplicates mean a definition in a header. 4. Configure from an empty build folder only if the cache is stale.

## Checks

Build with `-Wall -Wextra`, run `ctest --output-on-failure`, then the tests again with AddressSanitizer and UBSan; ThreadSanitizer in a separate build for threaded code. Add `clang-tidy` and `clang-format` with the repo's config. Fuzz parsers of outside data. Never sleep in a test to wait for a thread.
