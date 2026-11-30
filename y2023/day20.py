#Task: https://adventofcode.com/2023/day/20
f = open('y2023/data/day20.txt', 'r')
lines = f.readlines()
f.close()

lines = [s.strip() for s in lines]
'''
Modules communicate using pulses. Each pulse is either a high pulse or a low pulse.
There is a single broadcast module (named broadcaster). When it receives a pulse, it sends the same pulse to all of its destination modules.
Flip-flop modules (prefix %) are either on or off;
Conjunction modules (prefix &) remember

 a single low pulse is sent directly to the broadcaster module
 you must wait until all pulses have been delivered and fully handled before pushing it again. Never push the button if modules are still processing pulses.
'''
def click_button(modules_ff,  modules_c ,states_ff, states_c, high=False):
    print(modules_ff, modules_c)
    return states_ff, states_c
def part1():
    config = {}
    modules_ff = []
    modules_c = []
    for line in lines:
        module,details = line.split("->")
        if module[0]=="%":
            module = module[1:].strip()
            modules_ff.append(module)
        elif module[0]=="&":
            module = module[1:].strip()
            modules_c.append(module)
        config[module]=[d.strip() for d in details.split(",")]            
    print(config)
    print(modules_c, modules_ff)
    
    states_ff = [0 for _ in range(len(modules_ff))]
    states_c = [0 for _ in range(len(modules_ff))]
    return 0


def part2():
    return 0
