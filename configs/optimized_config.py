"""
Optimized gem5 configuration with larger L1 cache
Configuration: Larger L1 (128kB), higher associativity (4-way)
"""

import m5
from m5.objects import *

# System setup
system = System()

# Clock domain configuration
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1GHz'
system.clk_domain.voltage_domain = VoltageDomain()

# Memory configuration
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

# CPU setup
system.cpu = TimingSimpleCPU()

# L1 cache configuration (optimized)
system.cpu.icache = Cache(size='64kB', assoc=4, tag_latency=2, data_latency=2,
                         response_latency=2)
system.cpu.dcache = Cache(size='128kB', assoc=4, tag_latency=2, data_latency=2,
                         response_latency=2)

# L2 cache bus
system.l2bus = L2XBar()

# Cache connections
system.cpu.icache.mem_side = system.l2bus.cpu_side_ports
system.cpu.dcache.mem_side = system.l2bus.cpu_side_ports

# L2 cache
system.l2cache = Cache(size='256kB', assoc=8, tag_latency=20, data_latency=20,
                      response_latency=20)
system.l2cache.cpu_side = system.l2bus.mem_side_ports

# Memory bus
system.membus = SystemXBar()
system.l2cache.mem_side = system.membus.cpu_side_ports

# Interrupt handling
system.cpu.createInterruptController()

# Memory controller setup
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

# Connect CPU ports
system.cpu.icache_port = system.cpu.icache.cpu_side
system.cpu.dcache_port = system.cpu.dcache.cpu_side
system.system_port = system.membus.cpu_side_ports

# Workload setup
binary = '/Users/corey/Documents/Cumberlands/MSCS531/Assignment 3/benchmarks/simple_test'

# Load benchmark
system.workload = SEWorkload.init_compatible(binary)
process = Process()
process.cmd = [binary]
system.cpu.workload = process
system.cpu.createThreads()

# Root setup
root = Root(full_system=False, system=system)

# Initialize simulation
m5.instantiate()

print("=" * 60)
print("OPTIMIZED CONFIGURATION (Larger L1)")
print("=" * 60)
print(f"L1 I-Cache: 64kB, 4-way (OPTIMIZED)")
print(f"L1 D-Cache: 128kB, 4-way (OPTIMIZED)")
print(f"L2 Cache: 256kB, 8-way")
print(f"Memory: 512MB DDR3-1600")
print("=" * 60)
print("Running simulation...")

# Run simulation
exit_event = m5.simulate()

print("=" * 60)
print("Simulation complete!")
print(f"Exit reason: {exit_event.getCause()}")
print("=" * 60)
print("\nCache Statistics:")
print(f"L1 D-Cache Hits: {system.cpu.dcache.overall_hits::total}")
print(f"L1 D-Cache Misses: {system.cpu.dcache.overall_misses::total}")
print(f"L2 Cache Hits: {system.l2cache.overall_hits::total}")
print(f"L2 Cache Misses: {system.l2cache.overall_misses::total}")
print("=" * 60)

# Save statistics
m5.stats.dump()
