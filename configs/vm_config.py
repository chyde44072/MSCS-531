"""
Virtual Memory configuration for TLB testing
Configuration: Testing TLB sizes and page configurations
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

# TLB configuration
system.cpu.dtb = X86TLB()
system.cpu.dtb.size = 64

# Instruction TLB
system.cpu.itb = X86TLB()
system.cpu.itb.size = 64  # 64 TLB entries

# L1 cache configuration
system.cpu.icache = Cache(size='32kB', assoc=2, tag_latency=2, data_latency=2,
                         response_latency=2)
system.cpu.dcache = Cache(size='64kB', assoc=2, tag_latency=2, data_latency=2,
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
print("VIRTUAL MEMORY CONFIGURATION")
print("=" * 60)
print(f"Data TLB Entries: 64")
print(f"Instruction TLB Entries: 64")
print(f"Page Size: 4KB (default)")
print(f"Memory: 512MB DDR3-1600")
print("=" * 60)
print("Running simulation...")

# Run simulation
exit_event = m5.simulate()

print("=" * 60)
print("Simulation complete!")
print(f"Exit reason: {exit_event.getCause()}")
print("=" * 60)
print("\nTLB Statistics:")
print(f"Data TLB Accesses: {system.cpu.dtb.rdAccesses}")
print(f"Data TLB Misses: {system.cpu.dtb.rdMisses}")
print(f"Instruction TLB Accesses: {system.cpu.itb.rdAccesses}")
print(f"Instruction TLB Misses: {system.cpu.itb.rdMisses}")
print("=" * 60)

# Save statistics
m5.stats.dump()
