def distance(program):
    distance = 0
    i = 0
  
    pairs_list = "roygbv"
    program_steps = []

    for step in program:
        new_i = pairs_list.index(step)
        delta_d = (len(pairs_list) - i + new_i)

        if delta_d%6 == 0:
            distance += 6
        else:
            distance += delta_d%6

        i = new_i

    return distance


## part 2
def helper(program):
    pairs = "rvbgyo"
    true_program = ""
  
    for x in pairs:
        if program.count(x) == 0:
             continue
          
        true_program += program.count(x)*x
      
    return true_program
