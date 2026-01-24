# Part 1 — Understanding Memory Hierarchy

This document summarizes the significance of memory hierarchy design and discusses key aspects required for high-performance computing systems.

## Memory Technologies

Different memory types have different speeds, sizes, and costs. SRAM is fast and used for caches (L1/L2) because it's quick and has good bandwidth, but it's expensive. DRAM is slower than SRAM but has much more capacity and costs less, so it's used for main memory. New memory types (like 3D-stacked DRAM, PCM, ReRAM) are somewhere in the middle - they offer different combinations of speed, size, and cost.

The memory hierarchy puts the fastest (and most expensive) memory closest to the CPU - that's registers and L1 cache. As you move away from the CPU, memory gets slower but cheaper and larger. The farther away (DRAM, disk storage), the slower but much bigger it is. The goal is to find the right balance between speed and cost for each level.

## Advanced Cache Optimization

There are several ways to improve caches beyond just making them bigger or more associative:

- **Prefetching:** Try to predict what data you'll need next and load it early. This helps hit rates but can waste memory bandwidth if predictions are wrong.
- **Victim caches:** A small cache that stores recently kicked-out data, so if you need it again, you can get it quickly without going to main memory.
- **Cache partitioning:** Give different programs their own reserved space in shared caches so they don't fight over the same lines.
- **Replacement policies:** Decide which cache lines to kick out when the cache is full. LRU (Least Recently Used) is common, but newer policies like RRIP can work better.

All these techniques try to reduce cache misses and the time it takes to get data from slower memory. How well they work depends on the program's memory access pattern and how much bandwidth is available.

## Virtual Memory and Virtual Machines

Virtual memory lets each program think it has its own block of memory. The processor and operating system work together to translate the program's addresses to real memory addresses. Here's what matters:


- **Address translation:** Programs use virtual addresses, but the CPU actually needs physical addresses. A TLB (Translation Lookaside Buffer) caches address translations to avoid looking them up in memory every time.
- **Page size:** Bigger pages reduce translation overhead but might waste memory. Smaller pages use memory efficiently but need more translation lookups.
- **Page replacement:** When memory is full, the OS decides which page to evict. LRU (Least Recently Used) is a common choice.

Virtual machines (VMs) add another layer - now you have to translate guest virtual → guest physical → host physical addresses. This is slower, so special techniques (nested page tables, shadow page tables) help speed it up.

## Cross-Cutting Issues and Trade-offs

Memory hierarchy design is all about making trade-offs. Here are the main ones:

- **Cost vs. performance:** More cache makes things faster but takes up more chip area and uses more power. You have to decide what trade-off works for your goals.
- **Power:** Bigger caches and aggressive prefetching use more power. You can help by gating clocks or turning off unused parts.
- **Complexity vs. predictability:** Fancy cache policies and dynamic partitioning can improve average performance, but they make the system harder to understand and debug. Real-time systems sometimes prefer simpler, predictable designs.
- **Shared resources:** When multiple programs run together, they compete for cache space. Partitioning and priority systems can help, but they add complexity.

## Emerging Trends

New memory technologies are changing how we think about memory hierarchy. 3D-stacked memory (HBM) gives us more bandwidth right next to the CPU. Chiplets let us put memory controllers closer to where they're needed. Persistent memory (like Intel Optane) blurs the line between memory and storage. These changes mean we need new designs for caches and data placement.

## Summary

Memory hierarchy design is one of the most important parts of computer architecture. It's all about trading off area, speed, bandwidth, and power to get the best performance. Small, fast caches near the CPU combined with large, slow memory farther away give us the best of both worlds. And there's always new stuff to try - prefetching, better associativity, virtual memory tuning - but everything comes with a cost.

## References

gem5 Simulator. (2024). gem5 Documentation. https://www.gem5.org/documentation

Hennessy, J. L., & Patterson, D. A. (2017). Computer Architecture (6th ed.). Elsevier S & T. https://reader2.yuzu.com/books/9780128119068

Mutlu, O. (2023). Memory Systems and Memory Hierarchy Design. Carnegie Mellon University Lecture Notes. https://www.cs.cmu.edu/~213/lectures/09-memory-hierarchy.pdf.
