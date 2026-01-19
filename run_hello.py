from m5 import objects
from m5.objects import *
import m5

system = System()
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1GHz'
system.clk_domain.voltage_domain = VoltageDomain()

system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]
system.mem_ctrl = DDR3_1600_8x8()
system.mem_ctrl.range = system.mem_ranges[0]

system.cpu = TimingSimpleCPU()
system.membus = SystemXBar()


try:
    system.cpu.icache_port = system.membus.slave
    system.cpu.dcache_port = system.membus.slave
except Exception:
    pass

system.cpu.createInterruptController()


system.workload = SEWorkload.init_compatible('hello')
system.cpu.workload = system.workload
system.cpu.createThreads()

root = Root(full_system=False, system=system)
m5.instantiate()
print('Beginning simulation!')
exit_event = m5.simulate()
print('Exiting @ tick {} because {}'.format(m5.curTick(), exit_event.getCause()))
