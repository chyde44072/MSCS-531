# Assignment 2 — gem5 x86 Hello World

Steps to reproduce locally and in gem5:

- Build locally (macOS):

```bash
cd "$(pwd)"
clang hello.c -o hello
./hello
```

- Clone and build gem5:

```bash
sudo apt-get update
sudo apt-get install python3 scons gcc g++ build-essential
git clone https://gem5.googlesource.com/public/gem5
cd gem5
scons build/X86/gem5.opt -j4
```
