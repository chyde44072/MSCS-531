# Assignment 2 Report — gem5 Hello World

## Objective
Run a simple `Hello, World!` program under gem5 (x86 ISA) and document steps, output, and lessons learned.

## Steps Performed
- Environment setup commands used
- gem5 clone and build commands
- Compile `hello.c`
- Run in gem5 using `configs/example/se.py -c hello`

## Challenges Encountered
- Long build times and high resource usage when compiling gem5 (requires multiple GBs of RAM and significant disk space).
- Dependency and toolchain mismatches across host OSes (macOS vs Linux) causing build failures or extra configuration.
- Difficulty locating the correct gem5 config/helpers for different gem5 versions; example scripts sometimes require small tweaks.
- Running gem5 in full-system mode or with device models can add complexity beyond SE mode (more setup and images required).

## References
- Hennessy, J. L., & Patterson, D. A. (2017). Computer Architecture (6th ed.). Elsevier S & T. https://reader2.yuzu.com/books/9780128119068
